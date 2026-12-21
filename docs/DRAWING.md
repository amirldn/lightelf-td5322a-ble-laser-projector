# Drawing for a cheap galvo laser

These are techniques for making frames that look good on a Light Elf projector and survive its slow BLE link.
The code is in `lightelf/art.py`. The looks are in `shows/nye_countdown.py`, `shows/brand.py` and `shows/beams.py`.

## The point format

A frame is a list of points `[x, y, colour, control]`:

- **x, y**: projector space, −400…400 on both axes, +Y up. **Stay inside ±340** (`art.PROJECTOR_LIMIT`), because the
  edges distort and clip.
- **colour**: 1 red, 2 green, 3 blue, 4 yellow, 5 cyan, 6 purple, 7 white. **0 = blanked**: the galvos travel to
  this point with the laser off.
- **control**: the encoder (`protocol.draw_points_command`) marks stroke starts and stops for this old-protocol unit.
  Without the stop marker the firmware blanks the last segment of each stroke early, leaving a gap.

A **stroke** is a polyline. `art.to_points(strokes, colour)` turns strokes into points. Each stroke starts with
one blanked travel point (a "blanked jump"), and `steps` interpolates extra points along each segment.

```python
from lightelf import art
pts = art.to_points([art.circle(200), art.polygon(120, 5)], art.COLORS["cyan"], steps=3)
art.preview_png(pts, "preview.png")
```

## The 160-point budget

Every point costs about 5 bytes, so a 160-point frame takes ~1.3 s on the wire at the safe rate. 160
(`art.DRAW_POINT_BUDGET`, from lightelf_laser) is the largest frame that sends reliably. Fewer points also means a
brighter, less flickery image, because each point gets more of the scan cycle.

- `art.fit_point_budget` thins a frame to the budget. It always keeps travel points and stroke ends, and drops
  interpolated midpoints evenly.
- `art.combine(*parts, budget=…)` merges sub-frames and thins the result.
- Budget per element, not per frame. The countdown digits are ≤ 45 points (≤ 0.42 s), so one digit lands every
  second with room for the 0.3 s gap. If you put three logos in one frame, each gets ~48 points and the corners turn
  into arrows. Two is the limit.
- Prefer **one continuous stroke** (the spark, the trefoil placeholder). Each blanked jump costs points and
  a little visible flicker.

## Text: single-stroke Hershey fonts

`art.text("HAPPY", height=150, y=90, font="Futural")` renders [Hershey](https://en.wikipedia.org/wiki/Hershey_fonts)
vector fonts: single-line glyphs, which is how a laser wants to draw. Text auto-shrinks to fit ±340.

- **Futural** (simple sans) is the cheapest and most legible. **Roman Duplex** doubles every stroke, so it costs ~2×
  the points and gets visibly thinned in long strings. Keep it for short, big things like years and single digits.
- **Script / Cursive / Times** are for one or two characters, for variety.
- About 12–14 characters at a readable size is the limit for one frame. Two lines (big word + smaller line) read
  better than one long line.
- Multi-colour words: build each word separately with its own colour and `art.combine` them.

## Colour

Each point carries its own colour, so a single frame can hold a **gradient**. `shows/brand.py:gradient()`
recolours lit points in bands along x or y (`ice` cyan→blue→purple, `sunset` yellow→red→purple…). Use per-character
colours for years (`year_rainbow`), alternate colours on firework rays, and so on.

Use a small palette per section rather than a rainbow everywhere: warm for welcome, cool for tension, and save
"colour jump" or multi-colour for the payoff.

## Motion: let the projector do it

Never animate by streaming frames (see [FINDINGS.md](FINDINGS.md#1-ble-pacing-send-little-send-slowly-never-stream)).
Send one frame with a **cnf motion block** and the projector animates it smoothly by itself:

| Preset | cnf | Look |
|---|---|---|
| coin | `{8: 150–220}` | vertical-axis spin (coin flip); higher = faster |
| flip | `{7: 170–200}` | horizontal-axis tumble |
| zoom | `{7: 170, 8: 170}` | both together read as a zoom pulse |
| tumble / chaos | `{7: 160, 8: 230}`, plus `11` | combined spins, plus warp for the wildest look |
| ticker / scroll | `{9: 150}` / `{10: 140}` | horizontal / vertical drift |
| warp | `{11: 110–220}` | barrel wave; above ~200 text stops being readable |
| roll | `{6: 150}` / `{6: 220}` | 2D rotation about the centre: clockwise / anticlockwise |
| grow / pulse | `{5: 30}` / `{5: 110}` | grows out of a point on a loop / breathes |
| smaller | `{4: 100}` | a fixed size (about half) |

The horizontal scroll brings the frame back **mirrored**, so never scroll an arrow or a word you need read one
way: step it across in a few small frames instead (`shows/signage.py`).

Use motion like a lighting designer: hold it back early in a show, give big moments a still beat first (3-2-1 stop
moving and grow), and follow peaks with a calm look or darkness.

A frame **traces itself in** while it arrives (~0.5–1.3 s). Use that as a reveal out of a blackout instead of fighting it.

## Frames vs built-ins vs Program scenes

| | Your frames | Built-in effects | Program scenes |
|---|---|---|---|
| Content | anything you can draw in ≤160 points | 4 families × 50 canned animations | ~300 canned graphics (some animated), 13 channels each |
| Send cost | 0.3–1.3 s | ~0.2 s | ~0.05 s for a 1-scene hot-swap |
| Motion | cnf block (spins, scroll, warp) | its own animation, speed/size/colour/sound-reactive | flow, size, zoom, rotate, flips, moves, wave, draw-on |
| Title card | never | **on every family change** | never |
| Use for | text, logos, digits, custom geometry | rich animation, sound-reactive party looks | animated figures and fast changes without title cards |

Program scenes can also be **keyframes**: a list of up to 20 short scenes (0.1 s each) that the projector steps
through and loops by itself. Step the graphic, colour, size or a fixed rotate angle (0–64) and you get flipbook
animation with no streaming: a heart that beats, rings that ripple out, a starburst rushing at you, a firework
shell. See `shows/choreo.py`.

Use drawn frames and Program scenes for a show that must run without firmware title cards. If a standalone show
uses firmware family effects, keep them to one family and prime it before the audience arrives.

## Pictograms

`shows/icons.py` is a kit of about 30 single-stroke pictograms (heart, skull, eye, flag, runner, hand, question
mark...), 5-50 points each, drawn in a ±100 box and placed with `icons.icon(name, step, colors, size, x, y)`. Each
has two or more **steps** (the same picture a moment later) and a firmware motion that suits it: send step 0 on a
beat, the next step a half bar later, and let the cnf motion move it in between. `icons.double_vision` prints any
frame twice in two colours, out of register. `python -m shows.icons out.png` writes a contact sheet. When drawing a
new one: corners only (every vertex is a point), one stroke where you can, detail no smaller than a tenth of the
picture (a laser line is thick), and look at the sheet before using it.

## Designing for haze

With a haze machine you see the beam's whole path, so 2D shapes become 3D (`shows/beams.py`):

| On the wall | In haze | Motion that sells it |
|---|---|---|
| a line | a flat **sheet** of light | scroll it and the sheet sweeps (`{10: 140}`) |
| a circle | a hollow **cone** | zoom pulse and the cone breathes |
| rays | a **fan** of beams | coin flip and the fan swings |
| a few dots | separate solid **beams** | scroll / swing |

Use **very few points** (6–40). Fewer points means more dwell per point and brighter beams, and they send almost
instantly. Aim everything **above head height**.

## SVG logos

`art.svg_points(path, colour, size=560, budget=…)` flattens an SVG's lines, circles, rects and paths
(M/L/H/V/C/Q/A/Z) into strokes, then simplifies them to the budget (`lightelf/svg.py`, from lightelf_laser).

- Use **stroke outlines**, not filled shapes. Fills become their outline, and text in a logo turns into a mess of
  tiny contours.
- Fewer, bolder strokes survive thinning. Test at the real budget (`tools.logo` writes a preview PNG) and check
  sharp corners. Starved corners round into arrows.
- The repo doesn't ship logos. `shows/settings.py` points at your folder, and a placeholder knot stands in.

## Previews

Every tool writes PNG previews before sending anything (`art.preview_png`, `lightelf/sheet.py` contact sheets), so
you can design offline. The preview is the point set as drawn, which is close to what the wall shows. Brightness
and the speed of motion you can only judge on the laser.
