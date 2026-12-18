"""Contact sheets of the whole look library, and a check that every look can be sent.

  .venv/bin/python -m tools.gallery            # previews/library/*.png + a validation summary
  .venv/bin/python -m tools.gallery --check    # validate only (no images)

Validates every drawn frame (<= 160 points, inside the safe area, cnf block round-trips) and builds every
Program scene list. Sheets: one for the single looks of each module, one per scene kind (each scene's steps in
order). Nothing is sent to the projector.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from lightelf import sheet, show
from lightelf.program import scenes_command
from shows import beams, choreo, geometry, reel, scenes

OUT = Path(__file__).resolve().parent.parent / "previews" / "library"


def _cue(label: str, step) -> show.Cue:
    if step.scenes is not None:
        scenes_command(step.scenes)
        return show.program(0, label, step.scenes)
    if step.points is None:
        return show.encode(show.blackout(0, label))
    return show.encode(show.frame(0, label, step.points, step.motion))


def library() -> dict[str, list[show.Cue]]:
    """Sheet name -> cues. Building it is the validation: encode() raises on any frame that cannot be sent."""
    sheets: dict[str, list[show.Cue]] = {}
    sheets["looks-geometry"] = [show.encode(show.frame(0, name, *geometry.look(name)[:2])) for name in geometry.LOOKS]
    sheets["looks-haze"] = [show.encode(show.frame(0, name, f(), beams.MOTIONS[m])) for name, (f, _, m) in beams.LOOKS.items()]
    sheets["sequences"] = [show.program(0, f"seq:{name}", choreo.scenes(name)) for name in choreo.SEQUENCES]
    sheets["looks-reel"] = [show.encode(show.frame(0, name, f(), m)) for name, (f, _, m) in reel.LOOKS.items()] + \
                           [_cue(f"wall show {n}: {step.label}", step) for n, step in enumerate(reel.wall_show(), 1)]
    sheets["sequences-reel"] = [show.program(0, f"reel:{name}", build()) for name, (build, *_) in reel.SEQUENCES.items()]
    for name, scene in scenes.SCENES.items():
        steps = scene.build("ice")
        sheets.setdefault(f"scenes-{scene.kind}", []).extend(
            _cue(f"{name} {n}/{len(steps)} {step.label}", step) for n, step in enumerate(steps, 1))
    return sheets


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true", help="validate only")
    args = p.parse_args()
    sheets = library()
    frames = sum(1 for cues in sheets.values() for c in cues if c.kind == show.FRAME)
    programs = sum(1 for cues in sheets.values() for c in cues if c.kind == show.BUILTIN)
    print(f"{len(scenes.SCENES)} scenes, {len(choreo.SEQUENCES)} sequences, {len(geometry.LOOKS)} geometry looks, "
          f"{len(beams.LOOKS)} haze looks, {len(reel.LOOKS)} + {len(reel.SEQUENCES)} reel looks: {frames} frames and {programs} Program lists all valid.")
    if args.check:
        return
    for name, cues in sheets.items():
        path = sheet.contact_sheet(cues, OUT / f"{name}.png", captions=[c.label for c in cues], cols=10, tile=220)
        print(f"  {path}  ({len(cues)} tiles)")


if __name__ == "__main__":
    main()
