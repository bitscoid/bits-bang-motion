# Motion craft — curves, continuity, carriers, and review flags

Read this before writing timeline code, and again when a transition feels wrong.

Adapted from the same sources as the other BITS skills' `CRAFT.md` —
`Tarquished/motioner` (MIT, © 2026 Motioner contributors), written for 60 fps and
music-led edits. This workflow runs at **30 fps**, is **voiceover-led**, and uses
GSAP in a single paused timeline. Frame figures are halved and beat references are
spoken words from `music`/`audio/cues.js`, not music beats.

## 1. Curves by role

Choose the curve by what the motion *is*, not by how it feels in the moment.

| Role | GSAP | Note |
|---|---|---|
| Something arrives; the world responds | `power4.out`, 0.3–0.5 s | fast start, long settle — the default entrance |
| Object travels A→B; camera move | `power2.inOut` or `sine.inOut` | symmetric, no velocity break |
| Carrier morph / shared element | `power3.inOut` | decisive middle, gentle landing |
| Reveal growing from an element | `power3.out` from that element | leaves gently, fills fast |
| Whip / push-through | `power3.in` out, `power4.out` in | violent middle, cut at the peak |
| Exit that leaves the frame | `power2.in`, 0.12–0.18 s | only when it really leaves |
| Wind-up before a big move | small opposite move first | 5–10% of the distance |
| Tactile feedback | `back.out(1.4–3)` | overshoot only for things that are hit |
| Cutout entering from below | `back.out(1.4)` + drop-shadow | cartoon stage / collage |

Never `linear` for visible motion except constant drift and loop rotation. Never scale
UI-like elements from 0: start at 0.6–0.85 with opacity 0.

## 2. Velocity continuity — why motion feels choppy

The eye sees acceleration, not position. At 30 fps a velocity break is twice as visible
as at 60: each frame is a larger step.

- **Passing through a key:** never chain two tweens that each ease to zero at the key.
  One gesture is one tween through its keys; real stops are explicit
  (`tl.to({}, {duration: x})`).
- **One curve per gesture.** Never splice a fast part and a slow part.
- **Start from rest.** Check a curve by listing its per-frame distance for the real move
  length, not by eye: a 700 px, 15-frame move on `power4.out` travels roughly 3, 9, 17,
  28, 40 px per frame; a steep ease travels 16, 64, 140 px per frame and reads as a
  teleport.
- **Idle motion meets a handoff at zero speed.** A `sin` bob is at full speed when it
  crosses zero — shape it with `sin²`, or fade its amplitude out before another move
  picks the object up.
- **Camera breathing never jerks.** Use chained `sine.inOut` drift with no jump at
  segment boundaries (`references/techniques.md` §4b); a jump shows as HITCH at every
  join.
- **Pulses need an attack.** An element that jumps to full height in one frame reads as
  a glitch: rise over 2 frames, decay over 8–12.

## 3. Timing at 30 fps

Halved from the 60 fps source; starting points, verified on a contact sheet.

| Action | Frames |
|---|---|
| Chip / badge pop | 5–8 |
| Card or panel entrance | 9–14 |
| Large shared-element morph | 15–20 |
| Flood / full-screen reveal | 20–25 |
| Subtle camera push | 30–75 |
| Stagger between siblings | 2–4 |
| Readable hold for a line | 24 + 8 per word (0.8 s + 0.25 s/word) |
| Per-word text entry (`saySync`) | 0.3–0.45 s per word, `power4.out` |

Cuts and morph landings go on **the spoken word**, not on a music beat: narration leads.
Word times come from `audio/cues.js` (`window.CUES.voDelay` plus `seg.words[i].t`), not
from music and not from counting seconds. `saySync` rules: `references/voiceover.md` §5.

## 4. The carrier contract (scene-to-scene transitions)

Every morph has a **source** (drawn by the outgoing scene), a **carrier** (drawn only
during the morph) and a **target** (drawn by the incoming scene):

```
t  <  start       source only
start <= t < end  carrier only   (first frame = source pixels, last = target pixels)
t  >= end         target only
```

In GSAP the carrier is usually one DOM element tweened across scenes; the contract is
the same. Each rule comes from a real failure:

1. **Compute the source rect from the function that draws the source**, at `start` —
   including idle wobble, camera and anticipation. A carrier that starts from the
   design position jumps on its first frame.
2. **The target must be pixel-identical to the carrier's last frame**: rect, radius,
   fill, shadow, content size. Define both from one shared constant, never by eye.
3. **One carrier per travelling element.** A card becoming a screen while its title and
   rows move gets a carrier for the container *and* one per child; the container's
   carried content must exclude them, or the title draws twice.
4. **Stagger with a delay inside the window**, never by shifting `start`. A shifted start
   leaves an element drawn by nobody for one or two frames.
5. **Content swaps sequentially**: outgoing content ends before incoming content starts.
6. **Geometry, not scale.** Animate rect, radius and position. `scale` distorts corners,
   borders and shadows and softens text.
7. **One curve for the whole group**, so the handoff reads as one move.
8. **The rest of the incoming scene arrives around or after the carrier**, staggered
   outward — never already sitting behind it.
9. **Only the carrier moves at full speed.** Everything else has left or converged.
10. **Carried content stays live.** Render with the *current* frame state, not `start`; a
    frozen snapshot stops moving for the whole morph and teleports on the last frame.
11. **Match every property at both handoff frames**: rect, radius, fill, border, shadow,
    glow, decorations and motion.
12. **Things outside the carrier leave with an animation**, faded over 4–6 frames around
    `start`; they never vanish on the handoff frame.

## 5. Choosing a recipe

Pick from what the two scenes share, and vary recipes across the film.

| Scenes share… | Recipe |
|---|---|
| A container that grows, shrinks or moves | shared-element morph (one carrier + one per child) |
| Many small objects becoming one | converge: satellites fly on arcs under a hero carrier |
| A coloured element that can become the next background | flood or iris from that element, same colour |
| Two different shapes | path morph |
| A word and a word with a common chunk | letter morph, travel mode |
| Two lines with nothing in common | text roll — out, then in |
| A point of interest inside the scene | zoom-through until its fill is the next scene |
| A continuous world | whip-pan along one strip with directional blur |
| An action (tap, drop, burst) | action-driven reveal |
| Nothing in common | an intentional **cut on the spoken word**, with sound — better than a fake morph |

Default windows at 30 fps: container morph 15–20 frames, converge 18–24, flood 20–25,
path morph 15–20, letter roll 18–23, whip 7–9, zoom-through 10–15.

## 6. Review flags

Render a draft, build a contact sheet (`scripts/snap.mjs` + tile), and look for these.
Names are shared with the other three BITS skills; detection here is manual from
consecutive frames, plus the shipped detectors.

| Flag | Means | Usual cause |
|---|---|---|
| **POP** | one frame changes far more than its neighbours | a snap, mismatched layer swap, off-by-one `immediateRender`, spliced curve |
| **STUTTER** | a frame repeats while neighbours move | hold mid-travel, rounded positions, video clip at a different frame rate |
| **HITCH** | speed collapses for 1–2 frames then resumes | chained eases crossing a key |
| **FLASH** | brightness spikes and returns | an unintended white/black frame, layer missing for one frame |
| **BLANK** | a nearly uniform frame | nothing on screen: a gap between scenes |
| **COLORJUMP** | mean colour jumps in one frame | an unmotivated hue switch |
| **GHOST** | a region loses detail while barely moving | double exposure, crossfade, ghost text |
| **MUDDY** | contrast sags mid-window below both ends | carrier colour close to the background |
| **SOFT** | settled frames after are softer than before | upscaled raster, leftover blur |
| **HANDOFF-JUMP** | a small region jumps at the first/last morph frame | frozen carrier content, differing shadow, vanished element |
| **TELEPORT** | a small region changes in one frame | an object jump; also legitimate glyph pops — zoom in and decide |
| **JERK** | a still region goes to full speed in one frame | motion without ease-in on something already visible |

Expected, not defects: COLORJUMP in the middle frames of a planned flood; one POP at a
push-through whose colour already matches; BLANK on the first frames of a film that opens
before its subject appears.

Shipped detectors: `qc/cek.py output/<slug>.mp4` catches FLASH/BLANK (`blackdetect`) and
STUTTER (`freezedetect`) from the finished file; `qc/sync_gate.py` proves text appears at
its word (the most common TELEPORT); `scripts/snap.mjs shots <t>` gives zoomed crops
around a suspect handoff. **COLORJUMP, GHOST, MUDDY, SOFT and HANDOFF-JUMP** need a strip
of consecutive frames at each cut — inspect with your eyes, and state in the delivery
message which flags you checked and which you did not. A gate that silently reports
“clean” without looking is worse than no gate.

## 7. Where this fits the workflow

- Timeline stage: decide handoffs and their windows here; a morph is a timeline decision,
  not a scene detail.
- Build stage: the carrier contract governs scene code.
- QC stage: flags are advisory. Read them, write a verdict per scene boundary
  (`name (frames): GOOD/WEAK/BROKEN — what you saw, cause, fix`), and fix what is
  BROKEN.

Nothing here overrides the hard requirements in step 6d of `SKILL.md` (loudness, frame
contiguity, safe box, type and Three.js gates).
