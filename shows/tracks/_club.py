"""Stage directions for nine club scores. Protect the kick and the words before filling in the beams."""

from __future__ import annotations

import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics

COLORS = dict(red=m.RED, purple=m.VIOLET, yellow=m.GOLD, blue=m.BLUE, white=m.WHITE, cyan=m.CYAN, green=m.GREEN)
INK = dict(purple="violet", yellow="gold")


def words(audio, lyrics):
    if lyrics is None:
        path = Path(__file__).resolve().parents[2] / audio.replace(".mp3", "-lyrics.txt")
        lyrics = path.read_text() if path.is_file() else ""
    sections, _ = parse_lyrics(lyrics)
    return [line.text or line.asides[0] for _, lines in sections for line in lines if line.text or line.asides]


def caption(sections, bar, at):
    return next((label for n, label in reversed(sections) if bar(n) <= at), sections[0][1])


def report(audio, voice, lyrics, reveal):
    lines = words(audio, lyrics)
    return "\n".join(f"{at:7.2f}  {name:16} " + (lines[i] if reveal and i < len(lines) else "")
                     for i, (at, name, _) in enumerate(voice))


def fits(a, b):
    chained = show.is_program(a) and show.is_program(b)
    return b.at - a.at >= m.SEND_GAP + show.cue_seconds(b.commands[:1] if chained else b.commands)


class Stage(m.Score):
    def place(self, cue, **tags):
        """Insert a pickup only if both neighbours can still send, including Program mode switches."""
        prev = max((c for c in self.cues if c.at <= cue.at), key=lambda c: c.at, default=None)
        following = min((c for c in self.cues if c.at > cue.at), key=lambda c: c.at, default=None)
        show.encode(cue)
        if (prev is None or fits(prev, cue)) and (following is None or fits(cue, following)):
            return self._add(cue, **tags)

    def picture(self, at, name, k, colors, word="", role=""):
        icon = icons.ICONS[name]
        step = k % icon.steps
        prev = self.last(at)
        budget = self.grid.budget((at - prev.at) / self.grid.beat) if prev else 150
        font = ("Futural", "Times Italic", "Futural", "Times Roman")[k % 4]
        if word and budget >= 64:
            points = icons.icon(name, step, colors, 145, y=106)
            room = budget - len(points)
            if m.readable(word, "Futural", room):
                ink = INK.get(colors[1], colors[1])
                points += m.lettering(word, font, ink, 128, y=-140, budget=room)
                cue = show.frame(at, f"{role} · {name}", points, {11: 25 + k % 4 * 12})
                if self.place(cue, role=role, text=word, names=(name,)):
                    return
        points = icons.icon(name, step, colors, (205, 250, 228, 270)[k % 4], turn=(-6, 0, 6, 0)[k % 4])
        motion = {i: v for i, v in icon.motion.items() if i != 5} or {11: 45 + k % 4 * 20}
        if budget >= 24:
            cue = show.frame(at, f"{role or 'Picture'} · {name} {step + 1}", m.hard_fit(points, budget), motion)
            self.place(cue, role=role, text=None, names=(name,))

    def beams_at(self, at, label, specs, beats):
        scenes = self.grid.fit(specs, beats)
        return self.place(show.program(at, label, scenes), scenes=scenes)


def perform(grid, bar, end, cards, acts, hits, peak, story, voice, lines, breaks=(), cuts=()):
    """Hits give the four-step attack shape, the answer and its cut. Act patterns are in phrase order."""
    s = Stage(grid, bar)

    def act(at):
        return next((a for a in reversed(acts) if bar(a[0]) <= at), acts[0])

    for n, (group, shape, answer, label) in hits.items():
        _, _, colors, _ = act(bar(n))
        a, b = map(COLORS.get, colors)
        attack = [m.spec(shape, group, color=c, size=size, rotate=spin)
                  for c, size, spin in zip((a, b, m.WHITE, a), (0, 28, 0, 55), (227, 180, 212, 245))]
        s.dark(bar(n) - 1.00, f"Breath before {label}")
        s.beams(n, f"Impact · {label}", m.also(attack, flow=235) if n == peak else attack, 2)
        tail = answer(b, a, int(n) % 3)[:6]
        s.beams(n, f"Answer · {label}", m.also(tail, flow=212) if n == peak else tail, 2, beat=2)

    s.dark(end, "House dark")
    for cue in s.cues:
        show.encode(cue)
    for n, text in cards:
        at = bar(n)
        ink = act(at)[2][0]
        pts = m.lettering(text, "Futural", INK.get(ink, ink), height=160)
        if not s.place(show.frame(at, "Bill · " + text, pts, {11: 30}), text=text):
            raise ValueError(f"No space for {text}")

    # A scored instrumental answer can take a bar from a repeated call.
    for n in breaks:
        _, label, colors, patterns = act(bar(n))
        a, b = map(COLORS.get, colors)
        pattern = patterns[n % len(patterns)]
        specs = pattern(a, b, n % 3)[:12]
        s.beams_at(bar(n), f"{label} · {pattern.__name__}", specs, 4)

    # Two-beat exchanges. Budget the following sung drawing around the cut.
    for n, beat, pattern in cuts:
        at = bar(n, beat)
        _, label, colors, _ = act(at)
        a, b = map(COLORS.get, colors)
        specs = pattern(a, b, n % 3)[:4]
        if not s.beams_at(at, f"{label} · {pattern.__name__}", specs, 2):
            raise ValueError(f"No space for {label} at bar {n}, beat {beat}")

    for i, (at, name, index) in enumerate(voice):
        tokens = re.findall(r"[A-Za-z0-9']+", lines[i]) if i < len(lines) else []
        word = tokens[index].upper() if index is not None and -len(tokens) <= index < len(tokens) else ""
        s.picture(at, name, i, act(at)[2], word, f"Voice {i + 1}")

    for start, stride, names in story:
        for k, name in enumerate(names.split()):
            at = bar(start + k * stride)
            s.picture(at, name, k, act(at)[2])

    for n, (group, shape, _, label) in hits.items():
        colors = tuple(map(COLORS.get, act(bar(n - 2))[2]))
        scenes = grid.riser(lambda i: m.spec(shape, group, color=colors[i % 2], rotate=172 + i % 70),
                            4, 0.28, 0.1)
        s.place(show.program(bar(n - 2), f"Roll · {label}", scenes), scenes=scenes)

    for n in range(int((end - bar(0)) / (4 * grid.beat)) + 1):
        at = bar(n)
        if any(bar(h) - 1.00 <= at <= bar(h, 2) for h in hits):
            continue
        start, label, colors, patterns = act(at)
        j = n - start
        pattern = patterns[j % len(patterns)]
        a, b = map(COLORS.get, colors if j % 2 == 0 else colors[::-1])
        specs = pattern(a, b, j // len(patterns) % 3)
        if peak < n <= peak + 3:
            specs = m.also(specs, flow=235)
        if not s.beams_at(at, f"{label} · {pattern.__name__}", specs[:12], 4):
            s.beams_at(at, f"{label} · pickup", specs[:4], 2)
    return show.build(show.chain(s.cues))
