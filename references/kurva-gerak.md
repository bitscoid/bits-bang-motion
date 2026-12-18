# Motion curves — roles, speed continuity, carrier contracts, and review flags

Read this before writing timeline code, and read it again during a transition
feels wrong.

Same source as `CRAFT.md` on Remotion/HyperFrames skill:
`Tarquished/motioner` (MIT, © 2026 Motioner contributors), written for
60 fps and music based editing. This workflow runs at **30 fps** and
led by **voiceover**, so the frame number is divided by two and each beat references
is the spoken word of `audio/cues.js` — not seconds of music. Different
machines with other versions: here the live curve in GSAP
(`power4.out`, `back.out(1.4)`, `expo.out`), one timeline `paused`
in-`seek`, and each scene is a camera world — not a slide
on-off.

## 1. Curve per role

Choose curves based on **what the movement is**, not from how it feels in the moment.

| Role | GSAP | Notes |
|---|---|---|
| Something comes; the world responds | `power4.out`, 0.3–0.5 sec | fast start, long landing — default login |
| The object moves A→B; camera movement | `power2.inOut` or `sine.inOut` | symmetrical, without velocity breaks |
| Carrier morph / shared element | `power3.inOut` | steady center, soft landing |
| Reveal grows from an element | `power3.out` from that element's position | leaves slow, fills fast |
| Whip/push-through | `power3.in` is out, `power4.out` is in | middle fierce, cut at the peak |
| Exit frame | `power2.in`, 0.12–0.18 sec | only when it really goes |
| Wind-up before big moves | small movement in the opposite direction first | 5–10% distance |
| Tactile feedback | `back.out(1.4–3)` | overshoot only for "hit" objects |
| Elements enter from the bottom (cutout) | `back.out(1.4)` + drop-shadow | stage cartoon, collage |

Never `linear` for any visible motion, except constant drift and
round loop. Never scale from 0 for UI-like elements: from 0.6–0.85
with opacity 0.

## 2. Speed ​​continuity — the cause of "flaps"

The eye sees acceleration, not position. At 30 fps speed break **two
times more visible** than at 60: each frame goes further, so
the fracture lands in the frame that the audience is aware of.

- **Skip a key:** do not string two tween together
  ease to zero in that key. One move a tween through the key; real pause
  marked explicitly (`tl.to({}, {duration: x})`).
- **One curve per gesture.** Don't connect fast parts and slow parts.
- **Start from rest.** Check the curve by calculating the distance per frame for
  actual motion length, not by eye: 700 px motion, 15 frames
  on `power4.out` it runs roughly 3, 9, 17, 28, 40 px per frame — curve
  the steep ones run 16, 64, 140 px per frame and read teleport.
- **Idle motion ends at zero speed at the handover point.** A bob written with `sin` is at full speed when it passes zero — shape it with
  `sin²`, or dampen the amplitude before another motion takes over the element.
- **Camera breathing should not jerk**: chained `sine.inOut` drift
  no jump (`references/techniques.md` §4b); chain that jumps
  generates a HITCH at each connection.
- **Pulse requires attack.** Element that jumps to full height in one
  frames read glitch: up 2 frames, down 8–12.

## 3. Time at 30 fps

Halved from a 60 fps source; starting point, then the value from the contact sheet.

| Action | Frames |
|---|---|
| Pop chip/badge | 5–8 |
| Login card / panel | 9–14 |
| Large shared element morphs | 15–20 |
| Flood / reveal full screen | 20–25 |
| Smooth camera push | 30–75 |
| Stagger between siblings | 2–4 |
| Hold to read one line | 24 + 8 per word (0.8 s + 0.25 s/word) |
| Enter text per word (`saySync`) | 0.3–0.45 sec per word, `power4.out` |

Sharp cuts and morph landings are put **in the spoken word**, right
on the beat of the music: the narrative takes the lead. The time said it was from `audio/cues.js`
(`window.CUES.voDelay` + `seg.words[i].t`), not from music and not from
seconds. saySync rule: `references/voiceover.md` §5.

## 4. Carrier contract (transition between scenes)

Each morph has a **source** (old scene drawn), **carrier** (drawn
only during morph) and **target** (new scene drawn):

```
t   <  mulai         sumber saja
mulai <= t < akhir   carrier saja   (frame pertama = piksel sumber, terakhir = piksel target)
t   >= akhir         target saja
```

In GSAP carrier machines usually one DOM element is tween across
scene; the contract remains the same, and each item below was born out of failure
real:

1. **Compute the source rect from the function that draws the source**, on `mulai` —
   including idle wobble, cam, and anticipation. Carrier departing from
   the "design" position jumps in its first frame.
2. **Target pixels identical to the last frame of the carrier**: rect, radius,
   fill, shadow, content size. Define both from one constant
   together, not with the eyes.
3. **One carrier per moving element.** The card becomes a temporary screen
   the title and line follow: carrier for container *and* one per child — content
   The carrying container must exclude them, or the title is depicted in two
   times.
4. **Stagger with delay within the window**, not by shifting `start`.
   The shifting `start` leaves elements that no one has drawn one or two
   frames.
5. **Content changes sequentially**: old content finishes before new content
   start.
6. **Geometry, not scale.** Animate rect/radius/position. `scale`
   distort corners, borders, shadows, and soften text.
7. **One curve for the entire group**, so that the handover reads one
   movement.
8. **The rest of the new scene comes around or after the carrier**, stagger to
   outside. Don't sit behind him.
9. **Only the carrier is moving full speed.** The others are gone or
   has converged.
10. **Brought content stays alive.** Render with the *current* frame, no
    `mulai` — frozen snapshot stops moving during morph then teleports in
    last frame.
11. **Match all properties in the two hand frames**: rect, radius, fill,
    border, shadow, glow, decoration, and motion.
12. **Those outside the carrier come out with animation**, fade 4–6 frames in
    around `mulai`. Never disappears in the handover frame.

Transition menu between scenes (push-through, rotating card, object wipe
depth, and prohibition of flat blocks): `references/techniques.md` §4b–4c.

## 5. Choose a recipe

Choose from what the two scenes share, and vary the recipe between sections
movie.

| Two share scenes… | Recipe |
|---|---|
| container that grows/shrinks/moves | shared-element morph (one carrier + one per child) |
| many small objects into one | converge: satellite flies curved under carrier hero |
| colored elements that can be the next background | flood / iris of that element, same color |
| two different forms | path morph |
| words and words with the same chunk | letter morph, travel mode |
| two lines with no similarities | text roll — exit, then enter |
| interesting point in the scene | zoom-through until the fill becomes the following scene |
| continuous world | whip-pan along one strip with directional blur |
| an action (tap, fall, burst) | action-driven reveal |
| none | **cut in spoken word**, with sound — better than fake morph |

Default window 30 fps: container morph 15–20 frames, converge 18–24, flood
20–25, path morph 15–20, letter roll 18–23, whip 7–9, zoom-through 10–15.

## 6. Review flag

Render a draft, assemble the contact sheet (`scripts/snap.mjs` + tile), and look for this.
The names are shared with the four BITS skills; the detection here is manual,
of sequential frames — plus two ready-made detectors.

| Flag | Meaning | Common causes |
|---|---|---|
| **POP** | one frame changes much more than its neighbors | snap, swap mismatched layers, off-by-one `immediateRender`, connected curves |
| **STUTTER** | one frame repeats while its neighbor moves | hold in the middle of motion, rounded position, video clips with different frame rates |
| **HITCH** | speed collapse 1–2 frames then continue | chain ease that traverses key |
| **FLASH** | brightness spikes then returns | white/black frame accidentally, layer missing one frame |
| **BLANK** | almost uniform frame | not on screen: pause between two scenes |
| **COLORJUMP** | average color jump in one frame | change of hue without motivation |
| **GHOST** | one region loses detail while remaining virtually silent | double exposure, crossfade, ghost text |
| **MUDDY** | contrast plummets in the center of the window, below both ends | carrier color near background |
| **SOFT** | subsequent frames are blurrier than before | raster upscaled, blur remaining |
| **HANDOFF-JUMP** | small region jumps in first/last frame of morph | frozen carrier content, different shadows, disappearing elements |
| **TELEPORT** | small region changes in one frame | jumping object; pop valid letters also this shape — zoom and decide |
| **JERK** | silent region becomes full speed in one frame | movement without ease-in on something already visible |

Reasonable, not a defect: COLORJUMP in the middle frame flood which was planned;
one POP in a push-through hand whose color matches; BLANK in frame
first a film that opens before its subject appears.

Available detectors: `qc/cek.py output/<slug>.mp4` capture
FLASH/BLANK (`blackdetect`) and STUTTER (`freezedetect`) of the finished file;
`qc/sync_gate.py` ensures the text appears in the second (one of the shapes
TELEPORT most often); crop zoom for suspicious handover taken with
`scripts/snap.mjs shots <t>` around the object. **COLOR JUMP, GHOST,
MUDDY, SOFT, HANDOFF-JUMP** requires sequential frame strips in each cut — see
by eye, and write in the delivery message which one you checked and which
who doesn't; gate that quietly reports "clean" without looking further
worse than without gate.

## 7. Where it occupies the workflow

- Timeline step (time plan): decide on the handover and its window in
  here; morph is a timeline decision, not a scene detail.
- Build step: carrier contract sets the scene code.
- QC steps: flags are advisory. Read, write verdict per scene limit
  (`name (frame): GOOD/WEAK/BROKEN — what you saw, cause, fix`),
  and fix the BROKEN ones.

Nothing here rules out the harsh conditions in step 6d `SKILL.md`
(loudness, frame continuity, safe box).
