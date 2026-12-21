"""Timing and drawing tools for the leftfield set. Musical decisions live in the nine scores."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

from lightelf import show
from .. import icons, motion as m

INK = {"white": m.WHITE, "yellow": m.GOLD, "green": m.GREEN, "red": m.RED,
       "blue": m.BLUE, "purple": m.VIOLET, "cyan": m.CYAN}
PRISM = ("red", "yellow", "green", "cyan", "blue", "purple")


def tokens(page):
    """Only the short words chosen in a chart can reach the wall. A different page falls back to art."""
    words = {}
    for line in page.splitlines():
        if line.startswith("#"):
            continue
        for word in re.findall(r"[A-Z0-9]{2,10}", line.upper()):
            key = hashlib.sha256(word.encode()).hexdigest()[:16]
            words[key] = word
    return words


class Chart:
    def __init__(self, slug, bpm, origin, end, acts, hits, peak, font, motif):
        self.grid = m.Grid(bpm)
        self.origin, self.end = origin, end
        self.page = Path(__file__).resolve().parents[2] / "music" / f"{slug}-lyrics.txt"
        self.acts, self.hits, self.peak = acts, hits, peak
        self.font, self.motif = font, motif

    def bar(self, n, beat=0):
        return self.origin + (4 * n + beat) * self.grid.beat

    def act(self, at):
        return next((a for a in reversed(self.acts) if at >= self.bar(a[0]) - .001), self.acts[0])

    def where(self, at):
        return self.act(at)[1]

    def palette(self, at):
        if self.bar(self.peak) <= at < self.bar(self.peak + 8):
            return PRISM
        return tuple(self.act(at)[2].split())

    def picture(self, at, name, pose, caption="", label="Picture"):
        colors = self.palette(at)
        hero = icons.ICONS[name]
        step = pose % hero.steps
        # The lower band is always empty beneath a captioned figure.
        points = icons.icon(name, step, colors, 128 if caption else 220,
                            y=148 if caption else 0, turn=(0, -8, 7, 0)[pose % 4], each=len(colors) > 2)
        if caption:
            text = m.lettering(caption, self.font, "white", 125, y=-162, budget=76, width=302)
            points = m.hard_fit(points, 60) + text
        elif name == self.motif:
            points = m.hard_fit(points, 69) + m.radial(8 + 4 * (pose % 4), colors, 330, 275, 12 * pose)
        else:
            points = m.hard_fit(points, 95)
        move = {11: 148 + 8 * (pose % 3)} if caption else ({8: 162}, {6: 170}, {11: 190}, {7: 180})[pose % 4]
        cue = show.frame(at, f"{label} · {name.replace('_', ' ')} / {step + 1}", points, move)
        cue.names, cue.keyword = (name,), bool(caption)
        return cue

    def build(self, lyrics, pictures, vocals, titles, knots, natives, looks, credits, replies=()):
        from .. import library
        if lyrics is None:
            lyrics = self.page.read_text() if self.page.is_file() else ""
        words = tokens(lyrics)
        score = m.Score(self.grid, self.bar)
        for n, name, pose in pictures:
            score.cues.append(self.picture(self.bar(n), name, pose))
        for i, (at, name, pose, key) in enumerate(vocals):
            cue = self.picture(at, name, pose, words.get(key, ""), f"Voice {i + 1}")
            cue.role = f"voice-{i + 1}"
            score.cues.append(cue)
        for n, text, name, pose in titles:
            score.cues.append(self.picture(self.bar(n), name, pose, text, "Title"))
        for n, key in (*looks, *((n, "logo:knot_" + kind) for n, kind in knots)):
            at = self.bar(n)
            cue, = library.LIBRARY[key].cues(at, colors=self.palette(at)[:2], grid=self.grid, beats=4)
            if cue.points:
                cue.cnf[5] = 0
                if not any(v >= 128 for v in cue.cnf):
                    cue.cnf[11] = 165
            score.cues.append(cue)
        for n, look in natives:
            key = f"prog:animation_{look[0]}:{look[1:]}"
            cue, = library.LIBRARY[key].cues(self.bar(n), hold=self.bar(2) - self.origin)
            score.cues.append(cue)
        for n, offset, first, pattern in self.hits:
            at = self.bar(n) + offset
            a, b = map(INK.get, self.act(self.bar(n))[2].split())
            # Back-to-back stabs share a single build. Leave the holes between them black.
            if not any(0 < n - other < 2.5 for other, *_ in self.hits):
                score.riser(n - 1.5, "Riser · " + self.act(self.bar(n))[1],
                            lambda i: m.spec(first, color=(a, m.WHITE)[i % 2], rotate=64 - 5 * i, zoom=225),
                            3, .3, .1)
            score.dark(at - 1.14, f"Blackout before bar {n}")
            opening = m.spec(first, color=m.WHITE, rotate=220, zoom=222)
            chase = m.burst(m.RAINBOW, 0) if n == self.peak else pattern(a, b, 1)
            steps = [opening, m.OFF, m.spec(m.STAR12, color=a, rotate=234, zoom=232), *chase[:5]]
            scenes = self.grid.fit(steps, 2)
            cue = show.program(at, "Impact · " + self.act(self.bar(n))[1], scenes)
            cue.scenes, cue.impact = scenes, n
            score.cues.append(cue)
        for n, label, steps, beats in replies:
            score.beams(n, label, steps, beats)
        for n, text in credits:
            points = m.block(text, "Futural", "white", 120, height=160)
            score.frame(n, "Credit · " + text, points, {11: 140}, text=text)
        score.dark(self.end - .18, "End")
        anchors = sorted(score.cues, key=lambda c: c.at)
        # Metered interludes. Never insert another look during a build, animation or credit.
        for n in range(credits[0][0]):
            if any(start <= n < start + 2 for start, _ in natives):
                continue
            if any(first - 1.5 <= n <= first for first, *_ in self.hits):
                continue
            at = self.bar(n)
            prev = score.last(at)
            nxt = next(c for c in anchors if c.at >= at - .001)
            if nxt.at - at < 1.05 or prev and at - prev.at < 1.1:
                continue
            start, section, inks, patterns = self.act(at)
            k = n - start
            pattern = patterns[k % len(patterns)]
            a, b = map(INK.get, inks.split())
            cycle = k // len(patterns)
            if cycle % 2:
                a, b = b, a
            if self.peak <= n < self.peak + 8:
                steps = m.rainbow(pattern, k)
            else:
                steps = pattern(a, b, k % 8)
            style = ("twist", "flip", "pump")[(k + cycle) % 3]
            steps = m.busy(steps, style)[:min(16, round(40 * self.grid.beat))]
            candidate = score.fill(n, f"{section} · {pattern.__name__}", steps)
            if candidate and nxt.at - at < show.encode(nxt).seconds + .4:
                score.cues.remove(candidate)
        return show.build(show.chain(score.cues))
