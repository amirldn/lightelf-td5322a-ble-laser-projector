# All-night laser set (21:30–05:00)

Co-designed by two Claude agents (plan/curation + engine/runtime) after a critique round.
This file is the contract between `shows/night.py` (the plan) and `lightelf/live.py`
(the runtime). Change it before changing either side.

## Opening and ramp

- The connected projector stays off until 21:30. The wake-up opens with EPILEPSY WARNING and one blink, then a dark beat, a sparse line and a breathing cone. The wall-only version assembles the knot in place of those two haze looks.
- The welcome opens with YOU HAVE FOUND YOURSELF, the configured party title and year, then a thank-you. A dark beat leads into the large A-Knot and the host's explanation. The party messages and optional parrot card lead into the later shows and countdown teaser. A small A-Knot hands back to quiet ambience at 21:32.
- Until 22:30, long blue and cyan haze cues alternate with a small still or gently animated A-Knot. Draw Yourself signs lead this hour. Spotify audio can play throughout, with the first poll for synced visuals at 22:30.
- From 22:30 the ambient rotation starts at energy 2–3. The 23:00 phase opens the full pre-midnight range of 3–5. A Line title card can appear on the first Line effect if the projector was last left in another family.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| Source of truth | `shows/night_picks.json` in the repo is the only thing the show reads. The picker is an editor; Claude syncs it to the JSON on request (db → JSON), and the runner prints what it loaded and rejects unknown ids. | No silent drift between two copies; the show runs offline. |
| Midnight | `EVENT_MIDNIGHT = 2027-01-01 00:00 local`, hard-coded. `--rehearse` / `--at HH:MM` shift it for practice. | "Nearest midnight" is ambiguous and could fire a real countdown on a rehearsal night. |
| Curation primitive | Per effect: `energy` 1–5 + a few `tags` + optional gates (`not_before`, `sound_ok`, `max_per_hour`, `pinned_only`). Phases ask for an energy range + tag filters. | One slot per effect is too rigid (lightning fits build *and* peak). |
| Shape | Fill is mostly **set pieces** (3–6 cue mini-sequences with their own arc) plus single-effect fill; energy does a bounded random walk inside the phase range with a forced breather after ~4 high cues. | Random picks give a slideshow; authored contrast gives a show. |
| Moments | Time-based, every ~15 min (:00 hour marker + logo sting, :15/:45 safari drawing or message, :30 set piece); 30 min during sundowner/sunrise. | Cue-count rotation drifts with variable holds. |
| Hard vs soft | **Hard** cues (anchors + the countdown block) are prebuilt and validated up front, immutable. **Soft** cues are generated lazily, ~2 ahead. Invariant: a soft cue may start only if `now + cue.seconds + GAP + margin ≤ next_hard.send_start`; otherwise idle. Overrides obey the same check. | The countdown can never be displaced or late. |
| Determinism | Dry run walks the same seeded generator with no overrides ⇒ identical to an un-overridden night. After the first live override the night diverges by design. | Previewable, yet live. |
| Reserved looks | The countdown's signature effects (christmas 2/3/41/43, line 19/48, animation 23/35) are tagged `reserved`: excluded from 23:00 until after the countdown; HNY (christmas 43) is `not_before 00:00`. | Midnight must feel new; HNY at 22:00 would be a disaster. |
| Transitions | Phase change = 2–3 s blackout beat → logo sting → new phase's opening set piece. | "Blackout, hit, expand" at night scale. |
| Countdown fit | New "gather" phase 23:50–23:57 (low energy, cool) with anchors at 23:50 "10 MIN" and 23:55 "5 MIN". Countdown locked from 15 s before its first send through 00:04:23. The optional Eagle Rock handover shares the clock and runs independently of the laser link. | A peak → warm-static jump reads as a fault. |
| Clock | `time.monotonic()` on macOS stops during sleep and isn't NTP-disciplined. Resync wall clock before every soft cue / every 60 s idle; warn on jumps > 0.5 s; final sntp + resync at T-4:00; never resync inside a lock window. Run under `caffeinate -dims -w <pid>`, on AC power, lid open, Do Not Disturb on. | ±0.2–1 s drift over 6 h, unbounded if the Mac sleeps. |
| Link health | Heartbeat `laser.query()` every ~60 s in idle gaps (never within 3 s of a hard cue), plus one at T-3:45. Reconnect with backoff; after ~5 identical tracebacks stop looping and say so loudly. | Unacked writes hide a dead link until the next send. |
| Hardware rest | Dark rests during dinner/speeches; cap heavy-motion frames per hour. | 11 h of galvo motion on a consumer unit. |

## Operator keys (stdin, single key + Enter)

`n` next soft cue · `h` hold this look (soft paused, hard still fires) · `b` go big (peak set piece, energy +1 for 5 min) · `m TEXT` message frame · `p` pause for speeches (blackout + hold) · `r` resume · `!` panic (power off). Inside a lock window only `!` and `r` are accepted. Every override is logged with wall time.

## Motion vocabulary (cnf block = DMX channels CH4..CH16)

The draw command's 13 cnf values line up with the manual's DMX channels CH4–CH16 (13 channels).
Indices 7–11 match what was observed on this unit. Update 2026-12-18: 4 (size), 5 (grow / shrink / pulse) and 6 (2D
rotation) are now confirmed too and 12 (draw-on) does nothing: see [FINDINGS.md](FINDINGS.md) §4. The table below is the manual's.

| cnf | DMX | Manual says | Status |
|---|---|---|---|
| 4 | CH8 | size 0–255 | untested |
| 5 | CH9 | 0–15 size · 16–55 grow · 56–95 shrink · 96–135 size-pulse speed · 136–175 / 176–215 / 216–255 two/three/four-point irregular scaling | untested |
| 6 | CH10 | 0–127 rotation angle · 128–191 forward rotation speed · 192–255 reverse | untested |
| 7 | CH11 | vertical flip: 0–127 position · 128–255 speed | confirmed ("h-axis spin") |
| 8 | CH12 | horizontal flip: 0–127 position · 128–255 speed | confirmed (coin flip) |
| 7+8 | | both flipping ⇒ reads as a zoom pulse | confirmed |
| 9 | CH13 | 0–127 horizontal position · 128–255 horizontal circular movement | confirmed (scroll) |
| 10 | CH14 | 0–127 vertical position · 128–255 vertical circular movement | confirmed (scroll) |
| 11 | CH15 | 2–255 wave amplitude + speed (8 gears of 32) | confirmed (warp) |
| 12 | CH16 | static images only: 2–63 / 64–127 manual gradual drawing · 128–153 auto draw-on clockwise · 154–179 anticlockwise · 180–205 grow-then-shrink reversed · 206–255 grow-then-shrink same direction | integration saw "no visible effect"; retest with these bands |

## Interface

```python
# shows/night.py  (plan side)
EVENT_MIDNIGHT: datetime
class NightPlan:
    def hard_cues(self) -> list[Cue]                    # unbuilt Cues, at = s rel. EVENT_MIDNIGHT, cue.hard = True
    def lock_windows(self) -> list[tuple[float, float]] # (start, end) s rel. midnight; only panic/resume inside
    def phase_at(self, t: float) -> Phase               # name, energy range, hold range, sound prob...
    def next_soft(self, t: float, ctx: SoftContext) -> Cue | None   # one cue with cue.hold set; set pieces queue internally
    def inject(self, piece: str, t: float) -> None      # operator "go big" etc.
    def message_cue(self, text: str) -> Cue             # operator "m TEXT"

@dataclass
class SoftContext:
    seconds_until_next_hard: float   # the generator may prefer a shorter piece when this is small
    energy_bias: int                 # +1 for 5 min after "go big"
    recent: list[str]                # effect/piece ids already shown (most recent last)

# lightelf/show.py  (engine side, additive)
@dataclass(eq=False) class Cue: ... hard: bool = False; hold: float = 0.0
def fits_before(cue, now, next_hard) -> bool

# lightelf/live.py  (engine side): LiveRunner(plan, clock, laser|FakeLaser) — hard/soft scheduling,
# operator keys, resync, heartbeat, backoff.  tools/night.py: dry run (CSV timeline, energy strip PNG,
# per-phase contact sheets), --simulate --speed N, --rehearse/--at, --send --address.
```

## Update: haze, no gaps (user, 2026-12-17)

* The party runs **18:00 → 05:00 with no gaps**, and there is a **haze machine**. `HAZE = True` in `shows/night.py`.
* Haze-friendly content is weighted `HAZE_WEIGHT = 2` in fill: the projector's beam family (outdoor sheets, cones,
  aerial beams), the user's line picks that become beam shapes (fans, starbursts, rings → cones, stripes → sheets),
  and our own beam frames in `shows/beams.py` (light sheets, fans, cones, tunnels, dot-beams).
* Every :30 moment is a haze showcase (`haze_calm` / `haze_sweep` / `beam_storm`); "go big" injects `beam_storm`.
* Brand looks live in `shows/brand.py` (logo sting, signature reveal, viewfinder, offset-print echo, badge,
  ticker, NYE/PARTY stack, year lockups). No static tree/safari drawings and no Christmas-themed effects (user).
* **Safety:** beams must pass above head height. Tilt the projector up at the ceiling or a high wall; never let
  sheets, fans or dot beams cross faces.
* Hard cues carry `hold`; the countdown's cues are marked hard with holds = gap to their next cue (last: 120 s).

## Engine notes (runtime side, 2026-12-17)

Deviations from / additions to the interface above, as built in `lightelf/live.py` and `lightelf/show.py`:

* **SoftContext lives in `lightelf.live`** and has one extra trailing field, `seconds_since_last_hard`
  (small ⇒ a hard cue just interrupted; the plan may drop the rest of a stale set piece).
* **Cue** gained `id`, `energy` and a `key` property (`id`, else `family:index`, else `kind:label`); `recent` holds keys.
* **The runner owns soft timing.** It overwrites a soft cue's `at`/`send_start` (sent the moment it is asked for).
  It does not even call `next_soft()` when less than ~2.8 s (longest cue + gap + margin) remains before the next
  hard send or lock start, so the plan never loses a queued cue in normal operation. A cue that still doesn't fit
  is dropped with a "yields" log line (safety net, tested).
* **Defaults:** soft `hold` 0 ⇒ 20 s; hard `hold` 0 ⇒ soft resumes 10 s after it; message hold 0 ⇒ 15 s;
  `next_soft()` returning None ⇒ the current look stays and the plan is asked again in 15 s (no darkness).
* **`hard_cues()` may be called more than once** (tools.night uses it to find the start); return fresh or
  idempotent cues. The runner builds them with `show.build(..., assume_builtin_before=True)`.
* **Link failures retry forever** (backoff 1→10 s, 0.5 s when a hard cue is <30 s away) and shout every 5th identical
  failure, instead of giving up: at a party the projector may just have been power-cycled. The "stop after ~5
  identical tracebacks" rule applies to **plan** errors: soft fill switches off, hard cues keep running.
* **Pre-lock:** clock check + resync at lock start − 60 s, heartbeat at lock start − 30 s. After a reconnect or
  `r` inside a lock window, the most recent missed hard cue is re-sent if it fits (catch-up).
* **Pause (`p`) and hold (`h`) do not stop hard cues** (anchors still fire during speeches); use `!` to stop everything.

## Title cards: the built-in family rule (tested on the laser, 2026-12-17)

* Each built-in family's effect #1 is a title card: "线条 Line", "动画 Animation", "Merry Christmas" (with a tree).
* The projector plays it whenever it **changes family**. Our own frames never change family, and switches
  inside one family never show it. Not maskable: laser-off for 2-4 s, sending the effect twice, and covering
  with a blank frame all failed (the card plays as soon as light is back). The stop-picture command is not the cause.
* So: the countdown uses only the LINE family plus our own frames (`nye_countdown.FAMILY`, enforced in `cues()`);
  the 23:50 gather phase switches the night to LINE; the night keeps one family per ~45 min block
  (`FAMILY_BLOCK_SECONDS`), giving ~15 cards in 11 hours; the Christmas family is banned.
* **Program mode (mode 7) shows NO title cards** (tested 2026-12-17, tools/program_test.py). Four stored scenes from
  four different groups (lines #3, Animation A #2, arcs #5, Animation B #0) looped for 20 s with no card on entry or
  between scenes. Seen: winged lion (Anim A #2), circles (arcs #5), woman opening hands (Anim B #0), a big line
  (lines #3). Scene = [shape, group, colour, colour flow, size, zoom, rotate, h-flip, v-flip, h-move, v-move, wave,
  draw-on] + play time x10; groups 25 apart (lines 0, arcs 25, bright dots 50, dots 75, Christmas 100, Anim A 125,
  Anim B 150); shape = 5 x picture (10 x for the dot groups). Up to 20 scenes, played by the projector itself.
  Still unknown: whether leaving Program mode for a built-in family shows that family's card, and how many
  pictures each group has on this firmware.

## Program mode survey (webcam-verified, 2026-12-17; tools/program_survey.py + a webcam recording)

* **Animation A/B graphics animate** on the laser (winged lion walks and flaps, colours change), no title card.
* **Scene lists hot-swap**: sending a new 1-scene list while Program mode runs changes the output at once
  (26-byte command, ~0.05 s). No need to re-enter the mode.
* Channels on a star (size 0 = full size, larger = smaller):
  flow 150 = colours cycle; size 60 = medium, 200 = tiny; zoom 150 = pulsing/squash animation;
  rotate 100 = fixed tilt, rotate 200 = continuous spin; h-flip 150 = tumble around the horizontal axis;
  v-flip 150 = coin flip; h-move / v-move 150 = drifting; wave 150 = wobbly lines; draw 150 = gradual draw-on loop.
* Colour 0 white, 40 cyan, 80 the graphic's own mixed colours, 120 red/purple, 160 red/white/blue,
  200 white/green/purple, 240 dashed green/white (fine sweep in survey 2).
* A multi-scene playlist starts at its **second** scene, then loops in order (heart -> HNY -> triangle -> heart).
* **Family memory:** Program mode and DIY frames do not change the projector's remembered built-in family. With the
  memory at "line", Line effect 25 -> Program -> Line effect 25 showed no card. So: Line effects + Program mode +
  our frames = zero title cards, as long as a Line effect is primed once before the party.
* The animation *family* effects are a different set from Program's Animation A/B graphics (some overlap:
  palm beach = A35, kangaroo = A33, bat = A19, lizard = A22, fish = A21).

## Survey 2 + rehearsal (webcam, 2026-12-17)

* Colour channel (triangle, steps of 16): 0 white, 16 red, 32 violet, 48 blue, 64 green, 80 the graphic's own
  colours, 96 green, 112-192 two/three-colour segments, 208-240 dashed segments.
* Motions at 140 vs 250: rotate slow vs fast spin; zoom slow vs fast pulse; flow slow vs fast colour cycling;
  wave mild vs heavy (250 nearly unreadable); draw slow vs fast draw-on; h/v-move slow vs fast drift.
* Hot-swaps every 0.5 s all landed; each new graphic draws itself in over ~0.25 s.
* Webcam stills of all 65 animated graphics (picker/program/, not published). Names in shows/program_picks.json.
* **Night rehearsal (tools.night --send --at 21:27, 5.5 min):** Line effects, Program looks and our frames mixed
  freely with no title card at any change. Dots group dropped (too faint).
* Line effects, Program looks and drawn frames share the night. The quiet opening uses drawn frames.

## Version 2: scenes, energy waves, the ring (2026-12-18)

Supersedes the "Shape", "Moments" and "Countdown fit" rows above. Principles: [show-craft.md](show-craft.md).

* **The night is built from authored scenes** (`shows/scenes.py`, 58 of them, plus the 11 signage scenes below): 2–8 steps each, with an arc
  (still → slow → fast) and dark beats. A step is a drawn frame, a Program sequence the projector plays itself
  (`shows/choreo.py`), or darkness. Kinds: `beam` (haze aerials, `shows/beams.py`), `geometry`
  (`shows/geometry.py`), `knot` and `type` (`shows/brand.py`), `safari` (`shows/safari.py`), `fire` (after
  midnight). Single looks from the picks only play as **interludes**, one or two between scenes.
  Our own interludes come from the look library (`shows/library.py`, [LIBRARY.md](LIBRARY.md)): sequences, haze
  looks and geometry at full length, and now and then a short **sting** (a pictogram stepping through its
  animation for 8-12 s, a beam pattern for 8 s, a reel sequence for 16 s; nothing that strobes). `STINGS = False`
  in `shows/night.py` turns them off.
* **Scene choice**: must fit the phase's energy range and kinds; then weighted towards the energy wanted now,
  the least-played scene, and a different kind from the last one (beams lead, then a picture, then beams).
* **Energy runs in waves, not a ramp.** Inside a phase the target climbs from the phase's low to its high across
  each stretch between two moments (15 min; 30 in the calm phases), then drops. The **moment** is the crest:
  :00 an A-Knot scene, :15/:45 a party-name or A-Knot scene, :30 a haze showcase, all at the phase's top energy.
* **Phase change** = dark beat → logo sting → the new phase's quietest scene. `new_year` opens with
  `fireworks_show` instead.
* **Held back until midnight**: anything tagged `reserved` (bursts, shells, the closing ring, the supernova) and
  every `after_midnight` scene (`fireworks_show`, `year_one`, `knot_spectrum`: the rainbow and the chaos spin).
* **The ring is seeded on the hour** (hard cues at 21:00:22, 22:00:22, 23:00:22): it pulses twice and settles a
  notch further shut each time. The countdown closes it completely and midnight bursts it open.
* **The countdown block is 23:50:00 → 00:03:52** and owns its own "10:00" and "5:00" markers, so the `gather`
  phase and the 23:50 / 23:55 anchors are gone; `peak` now runs to 23:50.
* **Safari is motion, never a picture**: eyes that blink (a flip on a tiny frame), a flock crossing (scroll +
  wave), paw prints appearing one a second, a striped sun climbing frame by frame and then shimmering, rain,
  wind in grass, and the projector's own animated creatures galloping across with `hmove`.
* `tools.gallery` renders every look and scene to `previews/library/` and validates that each can be sent.

## Signage: the board and the chips (2026-12-18)

The host wants wayfinding "every now and then": to the **draw-yourself board** and to the **take-home chips**
(a 3D-printed chip per guest, their name on it). `shows/signage.py`; every word and direction is a setting.

* **Soft, scheduled, never hard.** `night.SIGNS` is a list of (time, scene). When a slot comes due and the queue is
  empty, the plan queues that scene, provided the whole of it fits before the next hard cue (otherwise it waits;
  after 8 minutes it is dropped). So signage cannot displace an anchor and cannot enter the countdown's lock
  (23:49:45 → 00:04:23). Signage scenes are registered in `scenes.SCENES` with kind `sign`, which no phase lists,
  so they are validated and previewed with everything else but only ever play at their own times.
* **Where in the wave.** Slots sit at :07, :22, :37, :52: the trough between two quarter-hour moments, so a sign
  never competes with a crest, and the energy wave carries on as if it had not happened.
* **Cadence** (20 regular signs after 21:30, plus six guest rounds when a chip roster is set)

  | When | What |
  |---|---|
  | 21:37, 21:52, 22:07, 22:52, 23:37 | Draw Yourself, starting with the still sign and a pencil portrait. Later versions include the pencil trail and sweeping beam. |
  | 22:37 | A chip rolls out of a doorway. |
  | 22:22, 23:22, 00:37, 01:52, 02:52, 03:22 | Guest chip spinner, up to six names per round. |
  | 00:22 | The chip again, once the celebration is over. |
  | 01:07 → 04:22 | Chips every half hour as people start to leave; the board three more times (01:22, 02:22, 03:07). |
  | 04:37, 04:47, 04:54 | Last calls: "DON'T LEAVE WITHOUT YOUR CHIP", the exit sign, the last call again. |

* **Guest chip spinner.** Set `CHIP_NAMES` in the ignored `shows/settings_local.py` to the labels on the discs.
  Use `\n` for a two-line label. After a dark beat the palm chip flips about its horizontal axis and stops
  on each gold name, then the collection directions appear. The night seed shuffles the names separately
  from other scenes. Scheduled plays and `s chip_spinner` share the same order and finish the roster before
  starting a new shuffle. With no names, manual playback shows the year and the extra slots are omitted.
* **Two visual languages**, because both places may be on the same side. The board is cyan and white, drawn by
  a yellow pencil (a face that draws itself and winks, a scribble, an empty frame asking "YOU?", an easel).
  The chip is a green disc with gold lettering, and its way out is a door (exit-sign green, a walking figure). Signage keeps these colours in
  every phase: it must read as signage, not as the phase's palette.
* **Motion.** Chevrons march as three small frames a beat apart (a horizontal scroll would mirror them: see
  FINDINGS §4). A sheet of light steps across the wall and lands on the board's side. The chip coin-flips
  (cnf 8), rolls (redrawn a little further round at each step; the projector's own rotation, cnf 6, when it is
  centred) and grows out of a point (cnf 5). A face is drawn stroke by stroke with the pencil on the end of the line.
* **Settings** (`shows/settings.py`, overridden in the gitignored `settings_local.py`): `SIGNAGE` (off switch),
  `DRAW_BOARD_SIDE` and `CHIP_SIDE` (`left` / `right` / `none`, chips also `behind`; `none` drops the arrows and
  keeps the reminder), `DRAW_BOARD_LOCATION` and `CHIP_LOCATION` (said after the arrows when given),
  `CHIP_BAND`, `SIGNAGE_TEXT` (every line; a local dict only
  needs the lines it changes) and `MIRROR_X` (honoured in one place, `signage.side_sign`).
