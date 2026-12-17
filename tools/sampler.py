"""Labelled look sampler: puts a big number on the wall, then the look, so you can flag "number 7 broke".

Groups
  motions  the A-Knot with the motions the manual's DMX table suggests (size, 2D rotate, scale pulse,
           auto draw-on) - untested so far; these numbers say whether cnf 4/5/6/12 really do that
  logo     every brand look from shows/brand.py (logo sting, signature, viewfinder, echo, badge, ticker,
           stack, 2027 lockup)
  haze     the beam frames from shows/beams.py - best judged with the haze machine on

Usage
  .venv/bin/python -u -m tools.sampler                                  # dry run: key + contact sheet
  .venv/bin/python -u -m tools.sampler --send --address <id>            # motions + logo
  .venv/bin/python -u -m tools.sampler --send --address <id> --groups haze
  .venv/bin/python -u -m tools.sampler --send --address <id> --only 7,12   # replay single numbers

Every cue is one spaced frame (same safe path as the countdown); nothing is streamed.
"""

from __future__ import annotations

import argparse
import asyncio
import time
from pathlib import Path

from lightelf import show
from lightelf.sheet import contact_sheet
from shows import beams, brand
from shows.nye_countdown import logo, words
from shows.settings import LOGO_MARK
from tools.countdown import perform

OUT = Path(__file__).resolve().parent.parent / "previews" / "sampler"
LABEL_SECONDS = 2.5
LOOK_SECONDS = 9.0
LEAD = 50.0   # first label lands this long after start (connect + unlock happen in the first ~45 s)


def motion_items():
    knot = logo(LOGO_MARK, "cyan")
    return [
        ("motion: size small (cnf4=40)", knot, {4: 40}),
        ("motion: 2D rotate forward (cnf6=160)", knot, {6: 160}),
        ("motion: 2D rotate reverse (cnf6=220)", knot, {6: 220}),
        ("motion: scale pulse (cnf5=150)", knot, {5: 150}),
        ("motion: auto draw-on clockwise (cnf12=140)", knot, {12: 140}),
        ("motion: draw grow-then-shrink (cnf12=200)", knot, {12: 200}),
        ("motion: rotate + coin flip (cnf6=160, cnf8=160)", knot, {6: 160, 8: 160}),
    ]


def logo_items():
    palettes = ["ice", "sunset", "neon", "jungle"]
    out = []
    for n, (name, (factory, _, _)) in enumerate(brand.SET_PIECES.items()):
        palette = palettes[n % len(palettes)]
        for step in factory(palette):
            if step.points is not None:
                out.append((f"logo: {step.label} ({palette})", step.points, step.motion))
    out += [(f"logo: {s.label}", s.points, s.motion) for s in brand.year("2027") if s.points is not None]
    return out


def haze_items():
    steps = [beams.look_step(name, LOOK_SECONDS) for name in beams.LOOKS]
    return [(f"haze: {s.label}", s.points, s.motion) for s in steps]


GROUPS = {"motions": motion_items, "logo": logo_items, "haze": haze_items}


def build_cues(groups: list[str], only: set[int] | None):
    items = [item for g in groups for item in GROUPS[g]()]
    numbered = [(n, *item) for n, item in enumerate(items, 1) if only is None or n in only]
    cues, t = [], LEAD
    for n, label, points, motion in numbered:
        cues.append(show.frame(t, f"#{n} label", words(str(n), "white", 260)))
        t += LABEL_SECONDS
        cues.append(show.frame(t, f"#{n} {label}", points, motion))
        t += LOOK_SECONDS
    cues.append(show.blackout(t, "end: dark"))
    return numbered, show.build(cues)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--groups", default="motions,logo", help="comma list of: " + ", ".join(GROUPS))
    p.add_argument("--only", help="comma list of look numbers to replay")
    p.add_argument("--send", action="store_true")
    p.add_argument("--address")
    args = p.parse_args()
    groups = [g.strip() for g in args.groups.split(",")]
    unknown = [g for g in groups if g not in GROUPS]
    if unknown:
        p.error(f"unknown group(s) {unknown}")
    only = {int(x) for x in args.only.split(",")} if args.only else None

    numbered, cues = build_cues(groups, only)
    OUT.mkdir(parents=True, exist_ok=True)
    key = "\n".join(f"{n:3}  {label}   [{show.motion_values(motion)[1]}]  {len(points)} pts"
                    for n, label, points, motion in numbered)
    (OUT / "key.txt").write_text(key + "\n")
    print(key)
    looks = [c for c in cues if c.kind == show.FRAME and not c.label.endswith(" label")]
    sheet = contact_sheet(looks, OUT / f"sheet-{'-'.join(groups)}.png",
                          captions=[c.label for c in looks], cols=6)
    minutes = (cues[-1].at - cues[0].at) / 60
    print(f"\n{len(numbered)} looks, about {minutes:.1f} min. Key: {OUT / 'key.txt'}  Sheet: {sheet}")
    if not args.send:
        print("Dry run only. Add --send --address <id> to play it on the laser.")
        return
    if not args.address:
        p.error("--send needs --address")
    clock = show.ShowClock(time.time())
    try:
        asyncio.run(perform(cues, clock, args.address, connect_lead=45.0))
    except KeyboardInterrupt:
        print("\nStopped.")
        return
    print("Sampler done; the projector is dark.")


if __name__ == "__main__":
    main()
