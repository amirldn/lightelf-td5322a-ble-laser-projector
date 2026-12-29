"""Lyrics for music shows: read a pasted lyrics page and hand its lines to a song's vocal phrases.

The words are never in this repo. A show reads them at run time from a private file (music/<song>-lyrics.txt,
which git ignores): a lyrics page pasted as it comes.

    [Intro: Singer]             a header names the section (a page that lost the opening bracket still counts)
    a line                      its lines fill that section's vocal phrases, in order
    another line (an aside)     words in brackets are an ad-lib
    bar 94: a pinned line       a line pinned to the phrase at bar 94, whatever the headers say
    [01:23.45] a line           a line with the time it is sung (an LRC page): see `timed_lines`

Page furniture (a title line ending in "Lyrics", "Contributors", "Embed" and the like) is dropped. A show lists
its vocal phrases as `Slot`s (where in the song, which section of the lyrics); `assign` deals the lines out.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass

# section headers that mean the same part of a song
TAGS = {"intro": "intro", "predrop": "pre-drop", "prechorus": "pre-drop", "build": "pre-drop", "drop": "drop",
        "chorus": "drop", "refrain": "refrain", "verse": "refrain", "hook": "refrain", "bridge": "bridge"}
FURNITURE = re.compile(r"(?i)^(\d+\s+contributors?.*|translations?|you might also like|\d*embed|see .* live.*)$")
STAMP = re.compile(r"\[(\d{1,3}):(\d{1,2}(?:[.:]\d{1,3})?)\]")      # [01:23.45]
WORD_STAMP = re.compile(r"<\d{1,3}:\d{1,2}(?:\.\d{1,3})?>")
HEADER = re.compile(r"^\[?([^\]\[:]+)(?::[^\]]*)?\]$")      # [Verse], [Drop: Singer], and "Verse]" (a torn copy)


@dataclass
class Line:
    text: str                 # the sung words ("" if the line was only an aside)
    asides: list[str]         # the bracketed ad-libs on it


@dataclass
class Slot:
    """One vocal phrase, `beats` long from `bar` (bars may be fractions: 57.25 is bar 57, beat 1). kind: 'line'
    (the whole wall), 'hook' (where a title phrase is sung), 'caption' (a line under something else) or 'adlib'
    (an aside, small). `text` is what it says: the show's own words until a line of the user's takes it, None =
    no words (beams play instead)."""
    bar: float
    beats: float
    kind: str
    section: tuple            # (the lyric section it belongs to, which occurrence): ("refrain", 0)
    text: str | None = None
    look: object = None       # how it is dressed (a motion.Look)
    yours: bool = False
    half: bool = False        # its word groups land on the half bars (else it is one frame)
    rest: bool = False        # a repeat that is left to the beams (every other one, where the song is building)
    role: str = ""            # the show's own name for the phrase, if it needs to find it again ("verse 3")


# Letters that look Latin but aren't: lyrics sites slip Cyrillic and Greek look-alikes into copied text (a Cyrillic
# "е" in place of "e"), which the laser's fonts can't draw and which break matching words to pictures.
LOOKALIKES = str.maketrans("аеорсухіјѕԁԛԝАВЕКМНОРСТХІЈЅοαΑΒΕΖΗΙΚΜΝΟΡΤΥΧ",
                           "aeopcyxijsdqwABEKMHOPCTXIJSoaABEZHIKMNOPTYX")


def plain(text: str) -> str:
    """Text as the laser can spell it: look-alike letters made Latin and accents dropped (é -> e, ñ -> n)."""
    text = unicodedata.normalize("NFKD", text.translate(LOOKALIKES))
    return "".join(ch for ch in text if not unicodedata.combining(ch))


def timed_lines(text: str) -> list[tuple[float, str]]:
    """[(seconds, the sung words)] of an LRC page in order, asides left out; [] for a page with no times."""
    out = []
    for raw in plain(text or "").splitlines():
        stamps = STAMP.findall(raw)
        words = re.sub(r"\([^)]*\)", " ", WORD_STAMP.sub("", STAMP.sub("", raw)))
        if words := " ".join(words.split()):
            out += [(int(m) * 60 + float(s.replace(":", ".")), words) for m, s in stamps]
    return sorted(out)


def parse_lyrics(text: str, tags: dict | None = None) -> tuple[list[tuple[str | None, list[Line]]], dict[float, str]]:
    """A pasted lyrics page -> ([(section tag or None, its lines)], {bar: pinned line}). Section headers
    ([Refrain: Singer]) become tags (through `tags`, default TAGS, so "Chorus" and "Drop" are one thing; pass {}
    to keep the page's own names), (bracketed) words become asides, and the page's furniture is dropped: a
    first line ending in "Lyrics", "N Contributors", "Translations", "You might also like", "Embed" (also when
    it is glued to the end of the last line), blank lines and # comments."""
    tags = TAGS if tags is None else tags
    sections: list[tuple[str | None, list[Line]]] = [(None, [])]
    pinned: dict[float, str] = {}
    first = True
    for raw in plain(text or "").splitlines():
        line = re.sub(r"\d*Embed$", "", WORD_STAMP.sub("", STAMP.sub("", raw)).strip()).strip()
        if not line or line.startswith("#") or FURNITURE.match(line):
            continue
        if first and line.lower().endswith(" lyrics"):
            first = False
            continue
        first = False
        pin = re.match(r"(?i)bar\s+(\d+(?:\.\d+)?)\s*:\s*(.+)", line)
        if pin:
            pinned[float(pin.group(1))] = pin.group(2).strip()
            continue
        header = HEADER.match(line)
        if header:
            tag = re.sub(r"[^a-z]", "", header.group(1).lower())
            sections.append((tags.get(tag, tag), []))
            continue
        asides = [a.strip() for a in re.findall(r"\(([^)]*)\)", line) if a.strip()]
        sung = re.sub(r"\s+", " ", re.sub(r"\([^)]*\)", " ", line)).strip()
        sections[-1][1].append(Line(sung, asides))
    return [s for s in sections if s[1]], pinned


def matches_page(text: str, digest: str) -> bool:
    """Identify a known wrong recording's sheet even after changes in spacing or case."""
    return hashlib.sha256(" ".join(text.casefold().split()).encode()).hexdigest() == digest


def pin_captions(slots: list[Slot], text: str) -> list[str]:
    """Place private single-word captions at exact slot bars. Ignore unpinned page text."""
    _, pinned = parse_lyrics(text, tags={})
    by_bar = {slot.bar: slot for slot in slots}
    notes = []
    for bar, word in pinned.items():
        slot = by_bar.get(bar)
        if slot is None or len(word.split()) != 1:
            notes.append(f"bar {bar:g} needs a matching slot and a single word (not shown)")
            continue
        slot.text, slot.yours, slot.kind = word, True, "caption"
    return notes


def same(a: str | None, b: str | None) -> bool:
    """The same words, whatever the case and punctuation."""
    key = lambda t: re.sub(r"[^a-z0-9]", "", (t or "").lower())
    return key(a) == key(b) != ""


def assign(slots: list[Slot], sections: list[tuple[str | None, list[Line]]], pinned: dict[float, str] | None = None,
           hook: str | None = None) -> list[str]:
    """Deal a parsed page out to a song's slots (in place) and return notes about anything that had no room.
    Each section of the page goes to the slots of the same section and occurrence, in order: sung lines to its
    line and caption slots, asides to its ad-lib slots, and the title phrase `hook` to its hook slots (a
    section with only a hook slot gives it to whatever line comes). Lines before any header fill every slot in
    order; pinned lines go to the slot at their bar."""
    notes: list[str] = []

    def give(slot: Slot, text: str) -> None:
        slot.text, slot.yours = text, True

    def fill(pool: list[Slot], lines: list[Line], name: str) -> None:
        free = {k: [s for s in pool if not s.yours and s.kind in kinds]
                for k, kinds in (("hook", ("hook",)), ("line", ("line", "caption")), ("adlib", ("adlib",)))}
        for n, line in enumerate(lines, 1):
            if line.text:
                kind = "hook" if same(line.text, hook) and free["hook"] else "line"
                if not free[kind]:
                    kind = "hook" if free["hook"] and not same(line.text, hook) and not free["line"] else None
                if kind and free[kind]:
                    give(free[kind].pop(0), line.text)
                else:
                    notes.append(f"{name}, line {n}: no vocal phrase left for it (not shown)")
            for aside in line.asides:
                if free["adlib"]:
                    give(free["adlib"].pop(0), aside)
                else:
                    notes.append(f"{name}, line {n}: no room for its ad-lib (skipped)")

    seen: dict[str, int] = {}
    for tag, lines in sections:
        if tag is None:
            continue
        nth = seen.get(tag, 0)
        seen[tag] = nth + 1
        pool = [s for s in slots if s.section == (tag, nth)]
        if pool:
            fill(pool, lines, f"{tag} {nth + 1}")
        else:
            notes.append(f"{tag} {nth + 1}: the song has no such section here ({len(lines)} line(s) not shown)")
    loose = [line for tag, lines in sections if tag is None for line in lines]
    if loose:
        fill(slots, loose, "unsectioned")
    for at, line in (pinned or {}).items():
        slot = min(slots, key=lambda s: abs(s.bar - at))
        if slot.bar != at:
            notes.append(f"bar {at:g} has no vocal phrase: its line went to the nearest one, bar {slot.bar:g}")
        give(slot, line)
    return notes
