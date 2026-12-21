# Illustration and motion-graphics craft, adapted to this laser

Read this when the user asks for more ambitious imagery, "cooler" design, or a show that feels like a music video
rather than a sequence of icons. The sources are design-school and laser-vendor guides (listed at the end); the
"on this hardware" notes are how each idea maps onto steps sent on beats, firmware motion between them, ≤160
points a frame and Program lists for beams.

## 1. A world and a lead, not a sticker book

Give the show one illustrated world with a consistent line style (uniform stroke, one vocabulary of corners and
curves) and a palette per act, and a recurring character whose story follows the song. The same figure comes back
changed each section (posture, size, colour, surroundings), the way a music video has a lead.

## 2. Continuous-line illustration

Single-line drawing is the natural laser style: every curve, intersection and gap matters, line weight stays
uniform, and the subject is reduced to what one stroke can say (faces, hands, bodies, couples, everyday objects).
On this hardware one long stroke is also brighter and cheaper than many short ones (no blank jumps). Sketch, trace
to a centreline, then simplify to corners.

## 3. Morphs and metamorphosis

Motion-design practice: pick 1-3 key shape pairs that share at least two of shape, colour and volume; move the
largest, least detailed shapes first and add detail last; keep paths simple. A *direct* morph is smooth but slow;
a *max-speed* morph swaps shapes while they move and lets the eye fill the gap; a *50/50* morph mixes the two with
distracting secondary elements. On this hardware: build the morph as 3-5 interpolated keyframe steps with matched
point counts, sent on successive beats or half beats while a firmware spin, zoom or warp hides each swap. Chain
metamorphoses that carry meaning (a tangle becomes a rope becomes a hand).

## 4. Fake 3D and camera moves

Professional laser graphics put 3D animation along a camera path. Compute simple wireframes (a room, a tunnel, a
ring, a figure on a turntable) with a perspective projection per step, so each step is a new camera angle, and let
firmware rotation run between steps. Flying through a tunnel or pulling back to reveal the scene are the shots to
aim for. Through haze, beams themselves read as 3D (see `docs/DRAWING.md`, "Designing for haze").

## 5. Classic animation principles, laser-sized

- **Few key poses**, each strong; let the projector's motion do the in-betweens.
- **Anticipation**: a crouch or shrink step before a jump or hit that lands on the downbeat.
- **Follow-through / overshoot**: a step past the final pose, then settle.
- **Secondary motion**: sparkles, motion lines, sound arcs that reinforce the main move, never compete with it.
- **Easing**: step sizes that accelerate into and decelerate out of a move.
- **Choreographed offsets**: parts arrive one after another, not all at once.
- Precision over cartoon squash-and-stretch; one axis of movement at a time reads cleanest.

## 6. Kinetic typography as design

Mark the key words before animating; give them scale and emphasis. Let words form or sit inside the picture (text
on a path, a word that becomes the object, a word that breaks into sparkles), layer them with beams, and time
every entrance to the beat.

## 7. Abstract to figurative and back

Let abstract beam looks resolve into figures and dissolve back: wavy lines that read as arms reaching toward each
other won recognition at the ILDA awards. Two beams that reach across the room and become two hands touching is
exactly the kind of moment a lyric about touch should get.

## 8. A Delilah-style rewrite in practice

[Anymore](../../../../shows/tracks/anymore.py) follows a passenger in a red scarf through a rainy street. The
headlights establish the place, the glass and a ticket for two suggest an absent companion, and the camera
returns to the shelter to reveal an empty seat. At the end the passenger walks away and the scarf becomes the
horizon. The repeated props make the ending readable without an explanatory caption.

- **Storyboard the decisions.** Give each act an action and a visual consequence. On a repeated hook, change the
  character's posture, the object or the camera angle so the viewer learns something new. Sketch the bookend
  early so the opening plants what the ending pays off.
- **Let the words belong in the scene.** Use a destination board, thought cloud or similar story object when it
  suits the phrase. In Anymore, the same thought returns over a reaching, crouched and finally released figure.
  Set the lettering and its clear space first. Simplify the contour and figure before shrinking important glyphs.
  The finished thought cards held fully drawn for about 0.5 to 0.8 seconds before the next send began.
- **Give separate musical events distinct jobs.** A vocal return without the kick can reveal an empty seat. Save
  the biggest burst for the measured full-band attack and let the following phrase develop the story.
- **Review the sequence as well as the still.** Render a small contact sheet before committing to the full render.
  Inspect the actual haze frames after the word finishes and before the next frame starts to draw. Then check a
  short excerpt with the source audio to confirm the word, the reaction and the next attack read in order.

## Sources

- [Motion Design School: morphing study](https://motiondesign.school/blog/morphing-study-how-to-create-animated-transition/)
- [IBM Design: classic animation principles](https://www.ibm.com/design/language/animation/classic-principles) and [line-style illustration](https://ibm.com/design/language/illustration/line-style/usage)
- [Morningstar design system: motion](https://design.morningstar.com/foundations/motion)
- [Pangolin: how to draw in laser](https://pangolin.com/blogs/news/how-to-draw-in-laser), [designing laser shows](https://pangolin.com/blogs/news/designing-laser-shows), [3D laser shows](https://pangolin.com/blogs/news/3d-laser-shows)
- [ILDA awards 2024](https://ilda.com/awards2024.htm)
- [VectorSeek: continuous-line logos](https://vectorseek.com/logo-design/how-to-create-continuous-line-logos-with-minimal-elements/)
- [Linearity: kinetic typography](https://www.linearity.io/blog/kinetic-typography/), [Vyond: kinetic typography](https://www.vyond.com/blog/kinetic-typography-vyond-create-stunning-animated-text-videos)
