"""Stage directions shared by ten melodic scores. All timings and artwork live with the songs.

Each chapter gives a palette, a strip of pictures (one per bar, .N selects a cel,
@ an A-Knot, ~ a haze look, * the song's own drawing) and a counter-rhythm of
Program movements. A + movement doubles its cuts. Hits and sung words take
priority over the strip, which keeps its place even when the voice cuts in.
"""

from __future__ import annotations

import re
import unicodedata
from bisect import bisect_left
from dataclasses import dataclass
from pathlib import Path

from lightelf import show
from .. import icons, motion as m

COLORS = dict(white=m.WHITE, yellow=m.GOLD, red=m.RED, green=m.GREEN,
              blue=m.BLUE, cyan=m.CYAN, purple=m.VIOLET)
ARCS = set("RING FOUR_RINGS DASH_RING SPIRAL STAR_RING SWIRL SAW_RING IRIS SUN WAVY_RING FLOWER BLOOM PETALS".split())


def _words(source):
    """Keep private page numbering stable even with punctuation and accented letters."""
    for line in source.splitlines():
        if line.strip() and not line.lstrip().startswith(("#", "[")):
            plain = unicodedata.normalize("NFKD", line.upper()).encode("ascii", "ignore").decode()
            yield [re.sub("[^A-Z0-9]", "", word) for word in plain.split()]


def _room(left, right):
    seconds = (show.cue_seconds(right.commands[:1]) if show.is_program(left) and show.is_program(right)
               else right.seconds)
    # Leave the sung word intact until the next drawing starts tracing.
    gap = .76 if getattr(left, "role", "") == "voice" else .40
    return right.at - left.at >= seconds + gap


def _place(cues, cue, role):
    """Insert an optional fill only if the uploads on BOTH sides still fit."""
    show.encode(cue)
    i = bisect_left(cues, cue.at, key=lambda c: c.at)
    if (not i or _room(cues[i-1], cue)) and (i == len(cues) or _room(cue, cues[i])):
        cue.role = role
        cues.insert(i, cue)
        return True
    return False


@dataclass(frozen=True)
class Score:
    slug: str
    duration: float
    bpm: float
    zero: float
    chapters: dict
    impacts: dict
    vocals: dict
    emblem: list
    credits: tuple
    peak: int
    accents: tuple = ()

    @property
    def page(self):
        return Path(__file__).resolve().parents[2] / "music" / f"{self.slug}-lyrics.txt"

    def bar(self, n, beat=0):
        return self.zero + (4*n + beat)*60/self.bpm

    def chapter(self, n):
        return self.chapters[max((i for i in self.chapters if i <= n), default=0)]

    def where(self, t):
        n = (t-self.zero)*self.bpm/240
        return f"bar {n:5.1f}  {self.chapter(n + 1e-7)[0]}"

    def lines(self, lyrics):
        if lyrics is None:
            lyrics = self.page.read_text() if self.page.is_file() else ""
        lines = list(_words(lyrics))
        for t, (i, start, count) in self.vocals.items():
            yield t, " ".join(lines[i][start:start+count]).strip() if i < len(lines) else ""

    def slot_report(self, lyrics=None, words=True):
        return "\n".join(f"{t:7.2f}  {self.where(t)}  {word if words else len(word)}"
                         for t, word in self.lines(lyrics))

    def _hits(self, s):
        for n, (time, shapes, answer) in self.impacts.items():
            name, palette, _, _ = self.chapter(n)
            colors = [COLORS[c] for c in palette.split()]
            steps = [m.spec(getattr(m, p), "arcs" if p in ARCS else "lines",
                            color=colors[j % len(colors)], rotate=225 if j % 2 == 0 else 166)
                     for j, p in enumerate(shapes.split())]
            s.dark(time - 1.19, "cut to black")
            scenes = s.grid.fit(steps, 2)
            s._add(show.program(time, name + " / impact", scenes), scenes=scenes, role="impact")
            chase = getattr(m, answer)(colors[1], colors[0], n % 4)
            scenes = s.grid.fit(chase[:7], 2)
            s._add(show.program(time + 2*s.grid.beat, name + " / " + answer, scenes),
                   scenes=scenes, role="answer")

    def _picture(self, at, token, colors, i):
        from .. import library
        if token.startswith(("@", "~")):
            key = ("logo:knot_" if token[0] == "@" else "haze:") + token[1:]
            cue = library.get(key).cues(at, colors=colors, k=i)[0]
            cue.points = m.hard_fit(cue.points, 109)
            return cue
        if token == "*":
            points = icons.render(self.emblem, colors, 276, turn=(0, -12, 12)[i % 3])
            return show.frame(at, "signature", points, {6: 157} if i % 2 else {11: 168})
        name, _, cel = token.partition(".")
        icon = icons.ICONS[name]
        points = icons.icon(name, int(cel or i) % icon.steps, colors, 225)
        return show.frame(at, token, m.hard_fit(points, 105), icon.motion)

    def cues(self, lyrics=None):
        s = m.Score(m.Grid(self.bpm), self.bar)
        self._hits(s)
        end = self.duration - .52
        credits = end - len(self.credits)*2.55
        for i, card in enumerate(self.credits):
            points = m.stacked(card.split("/"), "Futural", "aqua" if i % 2 else "white", 145)
            s._add(show.frame(credits + 2.55*i, "credits", points), text=card, role="credit")
        s.dark(end, "curtain")
        for i, (t, word) in enumerate(self.lines(lyrics)):
            if word:
                palette = self.chapter((t-self.zero)*self.bpm/240)[1].split()
                color = palette[i % len(palette)]
                scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
                # A replacement lyric page can have longer words than the original.
                room = s.grid.budget(s.lead(t) - .05/s.grid.beat, cap=105)
                points = m.lettering(word[:12], "Futural", scheme, 194, budget=room, width=303)
                s.picture("vocal", [(t, points)], text=word[:12], role="voice")

        # Some pickups land between the last sung word and the blackout.
        for at, movement, color, beats in self.accents:
            steps = getattr(m, movement)(COLORS[color], m.WHITE)[:3]
            scenes = s.grid.fit(steps, beats)
            s._add(show.program(at, "pickup / " + movement, scenes), scenes=scenes, role="pickup")
        cues = sorted(map(show.encode, s.cues), key=lambda c: c.at)
        for n, (time, _, _) in self.impacts.items():
            colors = self.chapter(n)[1].split()
            flash = m.take_away(COLORS[colors[0]], COLORS[colors[1]])
            scenes = s.grid.riser(lambda i: flash[i % len(flash)], (time-1.19-self.bar(n-2))/s.grid.beat)
            cue = show.program(self.bar(n-2), "fuse", scenes)
            cue.scenes = scenes
            _place(cues, cue, "build")

        # Inside a drop, alternate full bars of dense cuts with large pictures.
        # Elsewhere the pictures lead and the movement answers in their gaps.
        fills = []
        for first, (label, palette, strip, rhythm) in self.chapters.items():
            colors = tuple(palette.split())
            pictures, moves = strip.split(), rhythm.split()
            stop = next((i for i in self.chapters if i > first), int(self.duration*self.bpm/240)+1)
            for n in range(first, stop):
                if self.bar(n) >= credits - 1 or n in self.impacts or n+1 in self.impacts or n+2 in self.impacts:
                    continue
                k = n-first
                token, move = pictures[k % len(pictures)], moves[k % len(moves)]
                punch = move.startswith("+")
                if not punch:
                    cue = self._picture(self.bar(n), token, colors, k)
                    _place(cues, cue, "picture")
                a, b = (COLORS[colors[(k+j) % len(colors)]] for j in (0, 1))
                steps = getattr(m, move.lstrip("+"))(a, b, k % 4)
                if punch:
                    steps = m.busy(steps[:8], ("pump", "twist", "flip")[k % 3])
                scenes = s.grid.fit(steps[:16 if punch else 5], 4 if punch else 2)
                at = self.bar(n, 0 if punch else 2)
                fills.append((show.program(at, label + " / " + move, scenes), scenes))
                if punch and len(steps) > 8:
                    short = s.grid.fit(steps[::2][:8], 4)
                    fills.append((show.program(at, label + " / " + move, short), short))
        for cue, scenes in fills:
            cue.scenes = scenes
            _place(cues, cue, "movement")
        # Short replies off the back of the lyric, before the next downbeat.
        for n, (time, _, answer) in self.impacts.items():
            colors = self.chapter(n)[1].split()
            for k in range(1, 8):
                if self.bar(n+k+1) >= credits or n+k+1 in self.impacts:
                    break
                a, b = (COLORS[colors[(k+j) % len(colors)]] for j in (0, 1))
                steps = getattr(m, answer)(a, b, k % 4)
                scenes = s.grid.fit(steps[:5], 2)
                for beat in (2, 3):
                    at = self.bar(n+k, beat)
                    cue = show.program(at, "reply / " + answer, scenes)
                    cue.scenes = scenes
                    if _place(cues, cue, "reply"):
                        break
        return show.build(show.chain(cues))
