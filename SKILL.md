---
name: bits-bang-motion
description: Builds kinetic typography (default) and explainer motion graphics in the browser — HTML + CSS + GSAP with a required Three.js scene — with results that move like real videos, not presentation slides. Every production delivers `output/<slug>.mp4` (30 fps, < 20 MB) plus `output/publish.txt`, and `index.html` as the openable source. Use when the user asks for kinetic typography, a motion graphic, an explainer/explanatory video, or compares a web animation to a PPT; or wants to render a web animation to MP4. All communication with the user is in Indonesian; every document in this skill is in English.
license: MIT
metadata:
  author: BITS
  author_url: https://github.com/bitscoid
  version: "1.22.1"
  updated: "2026-12-18"
  homepage: https://github.com/bitscoid/bits-bang-motion
---

# BITS Bang Motion — web motion graphics that are not a PPT

**v1.22.1 · MIT · [BITS](https://github.com/bitscoid/bits-bang-motion).** Derived from
[Bang Motion](https://github.com/bangtutorial/bang-motion) v1.19.0 by Bang Tutorial —
see `NOTICE` for original attribution. Change history: `CHANGELOG.md`; install notes:
`README.md`.

This skill is for any AI coding agent (open Agent Skills format). It contains the rules
and recipes for motion graphics that move like video, not like a presentation — follow
them before writing code. **Language split:** every document in this skill is English;
everything the user reads (chat, script drafts, delivery summary) is Indonesian.

## Where the rules live

Two homes, one test. A rule any engine can violate, whose numbers are the same on every
engine, and that can be checked without opening render code lives in
`bits-video-produksi: references/aturan-bersama.md`; this skill points to it and never
copies it. Everything else — engine, code shape, script names, library traps, per-job
recipes — lives here. The test and the complete map:
`bits-video-produksi: references/pembagian-aturan.md`.

- **Job types (§13):** kinetic typography (default) and explainer. No other types exist
  in BITS; opener/promo, bumper/ident, intro/outro and title/lower-third are removed.
- **Visual direction (§14):** free and composed per film from eight axes; the complete
  inspiration catalogue is `bits-video-produksi: references/gaya-explainers.md`. There
  are no starter files and no fixed style menu.
- **Typography (§8):** the eight registers and `capRatio` data are identical in all four
  BITS skills; select one with `window.BITS_TYPE_PRESET` and prove it with
  `python3 qc/type_gate.py`.
- **Three.js:** every film in this skill renders at least one real Three.js scene;
  `python3 qc/three_gate.py` enforces it.

## Never split this workflow across agents

Run every stage in one session: concept, script, assets, sync, render, QC. Do not hand a
stage to a subagent, task tool or another agent — the cue table, the timeline and the QC
numbers must stay in the same context. On an orchestrated host this workflow is the
orchestrator's own work. The only exception is looking at an image: if the main model
cannot see it, delegate that single call and keep every decision it informs.

## Vision routing

Asset analysis, reference-frame reading and QC contact sheets need the model to open an
image. Route the call by what the model can actually do.

1. **Try it directly first.** The main session reads the image itself; most runs stop here.
2. **Recognize the failure.** Empty `content` with no tool calls, a reply saying it cannot
   see the image, or a placeholder such as `[image omitted: ...]` all mean *no vision*,
   whatever the model list claims.
3. **Delegate once.** Hand that single image call to the `vision` subagent and use its
   text answer. Do not pick a model yourself or retry with another.
4. **Never loop.** One direct attempt and one delegated attempt. If both fail, ask the
   user for a text description.
5. **Vision is not final proof for large text.** A vision model can misread large type
   while the pixels are correct (measured: a board reported as “NEAREST” while its DOM box
   was correct). Final proof is a pixel count of the text colour in the coordinate band
   (`scripts/chip-centring.py`), not the model's word.

Writing, timing, scene code, rendering and every QC number stay in the main session. A
subagent returns a description; decisions built on it remain yours.

## Project structure — one shape for every film

Every project follows the BITS `struktur-proyek-video.md` layout:

```
<slug>/
  index.html                 the visual design + timeline (one openable file)
  script.txt                 narration text, no labels
  audio/                     voiceover.wav, music.wav, words.json, cues.js
  assets/                    fonts, images, footage
  output/                    the ONLY place for <slug>.mp4 and publish.txt
  qc/                        checker scripts (copy qc/ from this skill)
  work/                      intermediates; safe to delete
```

Full rules are in `bits-video-produksi: references/aturan-bersama.md` §1–3; this summary
loses to that file when they differ.

`output/` is the only place a finished film lives — the publish scheduler, video counter
and completeness checker read nothing else. File names are lowercase English:
`voiceover.wav`, `script.txt`, `script.txt` (never `naskah.txt`).

Slug naming, slug length and “always a new folder, never reuse an old project” are BITS
rules, not this skill's: `bits-video-produksi: references/aturan-bersama.md` §9. Read it
before creating a project folder.

## Prerequisites — browser, Node and ffmpeg

The mandatory deliverable is **MP4** at `output/<slug>.mp4` (30 fps, < 20 MB) plus
`output/publish.txt`. `index.html` is also delivered as an openable source — for watching,
scrubbing and revising, not as the final product.

Because MP4 is mandatory, **Node + puppeteer + ffmpeg are mandatory too**, not optional:
`scripts/export-frames.mjs` renders frames and ffmpeg muxes audio and encodes. Missing
tools are a blocker — ask the user to install them (`winget install Gyan.FFmpeg` or
`brew install ffmpeg`, then `npm i` for puppeteer). Never submit a screen recording as a
final MP4: it can drop frames. `index.html` must still play without `npm install`.

**ffmpeg is mandatory because MP4 is mandatory.** Check `ffmpeg -version` first. Without
ffmpeg the other work tools still work:

| Need | With ffmpeg | Without ffmpeg |
|---|---|---|
| VO boundaries (sentence/paragraph) | `silencedetect` | `scripts/vo-pauses.html` — open in the browser, pick audio, copy `SEG`/`PARA`; identical results (Web Audio, no install) |
| Audio duration/format | `ffprobe` | `DUR` from `vo-pauses.html`; play wav/mp3/m4a/ogg in the browser |
| Export MP4 | **required**: frames from `export-frames.mjs` → ffmpeg mux + encode < 20 MB | no MP4 = blocker; ask the user to install ffmpeg |
| Study a reference video | `fps=` + `tile=` extraction | ask the user for key-second screenshots, or inspect in a browser |

Without ffmpeg the workflow can still run up to VO sync; only submission stops.

## Fixed specifications

| Parameter | Value |
|---|---|
| Orientation + cap (`MAX_DUR`) | **9:16 `1080×1920` → 60 s** (Reels/TikTok/Shorts) · **16:9 `1920×1080` → 300 s** (YouTube). No reference and no user answer → **9:16**; 16:9 only when the user names it |
| Duration | VO + ~1 s lead-in + ~1.5 s tail, rounded up. The tail is already included in `CUES.dur`; do not add a second tail on the page |
| Frame rate | 30 constant fps; frame count = duration × 30 |
| Format | MP4, H.264 (high) + AAC stereo |
| File size | **< 20 MB required** — encode recipe in the checklist |
| Loudness | mix I ∈ [−17, −14] LUFS, true peak ≤ −1 dBTP, measured from the finished MP4 (`qc/cek.py`), never from the VO file |

These figures summarize `bits-video-produksi: references/aturan-bersama.md` §2–3; the
shared file wins if they differ.

## Player — none, autoplay, loop

Default deliverable: **no player or control panel on screen**. It plays immediately when
opened and restarts when finished (`onComplete → play(0)`; audio repeats too if present).
Hidden controls: `R` restart, `Space` pause. The scrub/clock panel appears only with
`?debug=1` (a review tool); `?clean=1` holds autoplay for export. If the browser blocks
autoplay with sound, hold frame 0 and start on the first click or keypress — never show
a “tap to start” label. This behaviour is part of the architecture; there is no starter
file.

## Structural restrictions — mechanically inspectable PPT tests

Other models (and you, when tired) fall into these patterns even after reading the laws
below. Before submitting, check the CODE, not a feeling:

1. `grep -c "class=\"scene\"\|<section" index.html` — if ≥ 3 scenes are `<section>`
   elements switched on and off with `autoAlpha`/opacity, that is a slide deck. A scene
   changes because the WORLD or CAMERA moves (camera move, whip to another angle,
   push-through, background change), not because a section fades. Valid exception for a
   stage-cartoon direction (`references/kartun-panggung.md`): a 96 px horizontal / 72 px
   vertical cut or shift between stages, because each live stage is full (≥ 10 objects in
   action), not a faded still image.
2. A visual thread persists: one subject (continuous action) OR one collage/paper/white
   world the camera explores (cartoons, photos, catalogue, sketch). Full-bleed photos
   alternating without a shared world → PPT. One picture plus one sentence per scene,
   alternating each scene, is still a slideshow even if the camera moves: each scene has
   3–5 elements entering incrementally per phrase (`references/explainer.md`).
3. Per scene, count text nodes: eyebrow/kicker + title + body/credits = 3 levels → PPT.
   Maximum two: one large number/sentence plus one world label. Kickers and eyebrows
   (“01 — FEATURES”, “02 — KITCHEN”) are prohibited — no step labels or step titles in
   the frame. The channel or category name (“BITS Style”, “Shirt Care”) is not drawn in
   the frame either. The frame contains scene-world content only. A document, stamp or
   date block with ≤ 3 short rows counts as one object, not a text level.
4. Ken Burns (scale 1.0 → 1.05 on a photo) as the only motion → PPT. Motion every second
   comes from the background motion language chosen in the style brief from
   `references/techniques.md` §7c (breathing camera on a textured background, moving
   gradients, floating blobs, live grain, light washes per segment, slowly rotating large
   shapes, rising particles, breathing grid, shifting ghost text, Ken Burns + parallax…).
   Sideways bars/lines/streaks (“lane”, “range”, “streak”, horizontal rain) have already
   appeared in two consecutive projects under different names: not a default; only when
   the theme is speed/flow, and never two projects in a row.
5. Fade + scale bump + light leak on every cut → PPT template. Use a whip to another
   corner, a cut to an instrument (map/speedometer/profile), a push-through.
6. **No starter template.** Build the film from the architecture and the topic; never
   copy a starter or a previous project's rig. Copying one is a template even if the text
   and colours change.
7. **Miniature is a slide.** Camera zoom < 1.08, leaving the subject the size of a thumb
   with empty ground filling half the screen, reads as PPT even when everything moves.
   Break the world into frame-sized stages, not one large map to wander
   (`references/kartun-panggung.md` Law 1).

Failing any point means rework before showing anything to the user.

## Types of work covered

This skill serves the two BITS job types defined once in
`bits-video-produksi: references/aturan-bersama.md` §13. Both use the same narrated
pipeline (VO + word timing + captions); no other job types exist.

| Type | Typical duration | Characteristics | Recipe |
|---|---|---|---|
| **Kinetic typography** — DEFAULT | 15–60 s | the text is the subject; split per word/letter; rhythm follows the audio | `references/techniques.md` + `references/type-presets.md` |
| Explainer / video explanation | 30–60 s (9:16) / 30–90 s (16:9) | sourced facts, entities on screen, changing points of view | `references/explainer.md` |

Kinetic typography is the default: when the user does not name another type, make kinetic
typography. Opener/promo, bumper/ident, intro/outro and title/lower-third are removed
from BITS — do not produce them.

Duration limits come from `bits-video-produksi: references/aturan-bersama.md` §2:
**9:16 max 60 s, 16:9 max 300 s**, following the voiceover (VO + ~1 s lead-in + ~1.5 s
tail, rounded up). The typical range above is a comfortable range, not a limit.

Visual direction is not a fixed style. It is composed per film from eight axes
(materials, composition, motion language, typography, colour/light, depth, rhythm/edit,
sound) with one original mechanism born from the topic — see
`bits-video-produksi: references/aturan-bersama.md` §14 and
`bits-video-produksi: references/gaya-explainers.md` (a catalogue of examples, not a
menu). There are no starter files: start from `references/architecture.md` and the topic.

## Explainer and characters: read before choosing shots

For the stage-cartoon direction (flat educational cartoons with characters), or any
revision that feels like a slideshow or miniature, read `references/kartun-panggung.md`:
one stage per scene, zoom 1.08–1.95, continuous inside a stage, 96 px cut/shift between
stages, jointed rig with manual transforms, zero captions, bright flat palette. Vary
sentences, visual beats, framing and stage changes. To build it directly in After
Effects, read `references/ae-bridge-higgsfield.md`. These guidelines are starting points;
font examples, scene counts and effects are not a universal recipe.

## Law #1 — It is video, not slides

The most common failure: scenes arranged as slides — title + sub-header + body copy + a
row of badges. It reads as PPT immediately and is rejected.

- **One short sentence + at most one main object per scene.** No kicker
  (“01 — FEATURE”), sub-heading, caption paragraph, feature chip/badge, or technical
  metadata (package name, long URL). Chips, buttons and labels that belong to the product
  UI being demonstrated are not extra text.
- **New information = new visual response.** In an explainer, change the state or action
  in the same world when still related; a new sentence does not have to mean a new shot.
- **A list of points becomes a visual response, not three automatic tiles.** Choose the
  method from the topic (one feature demonstrated, state change, objects transform, cards
  shuffled, grid tiles…); two consecutive films never use the same method.
- **The scene must be alive.** The camera may hold while an object brings action. Move
  the camera to follow or reveal something; never rely on fading or sliding text over a
  still background, or repeat the same pan/zoom in every segment.
- **“Zoom in-out” means shot size, not camera breathing.** When the video feels static or
  the user asks for zoom, move closer to the element telling the story (medium close-up /
  close-up), then back to wide with the next beat; breathing stays a few percent and is
  almost invisible (`references/techniques.md` §3b).

Read `references/anti-ppt.md` before designing any scene — it lists real violations and
their fixes.

## Law #2 — Deterministic or dead

No line reads the system clock. Every visual is a pure function of the frame timeline.
No `Date.now()`, no `Math.random()` without a fixed seed in the render path. Scrub,
snapshot, partial re-render and full export must produce identical frames. Keep one
master timeline (`window.__timelines[compositionId] = gsap.timeline({paused: true})`)
registered per the HyperFrames-style render contract used by the export script; a
`seek(t)` helper must pause the timeline with `suppressEvents` off (`tl.pause(t, false)`)
and re-run the camera update. State exposed for scripts: `window.OPENER = {tl, DURATION,
seek(t)}` plus `scripts/snap.mjs` contract (`seek` waits; two rAF ticks before capture).
Physics-like motion comes from closed-form functions of time, never frame accumulation.

## Law #3 — Direction comes from the topic, not from a template or a reference

A common failure: the previous film's look returns — same palette, font, background,
layout — because the model copies a starter or a reference. The animation can be good
and still fail: every film is about a different topic, and two films cannot share a face.

1. **Style brief first, code later.** Before writing code, write these lines and show
   them to the user with the beat rundown:
   - topic + three adjectives describing the feeling to leave behind;
   - **visual direction** composed from the eight axes of `aturan-bersama.md` §14
     (materials, composition, motion language, typography, colour/light, depth,
     rhythm/edit, sound) plus **one original mechanism** born from this topic;
   - palette: one main colour FROM the brand or theme, one background colour, one accent
     — state the hex AND source of each; colours not from the brand are marked
     “derived: reason”;
   - typography: pick a register in `references/type-presets.md` (display, meta, accent,
     weights and `capRatio`) and set `window.BITS_TYPE_PRESET = '<key>'` in `index.html`
     (`custom` plus `window.BITS_TYPE_CUSTOM` is valid when no row fits); state the
     reason in one sentence; never keep a default;
   - **fonts are always downloaded from Google Fonts into the project's `assets/fonts/`** —
     no machine-installed fonts and no built-in font catalogue. Every family the film
     uses is downloaded once and referenced from there (`@font-face` in `index.html`, or
     a Google Fonts link, both accepted by the gate); each file must be > 10 KB (below
     that is an HTML error page). Never use `src: local(...)`;
   - text emphasis: no word highlight, or one highlight form named in the brief —
     highlighting is optional, never a default;
   - background language per segment from the axes and §14 examples — neither dark nor
     light is the default; choose from the topic;
   - motion signature: one repeated movement type used as identity (object wipe, 3D roll
     per word, flying paper, drawn lines, colour blocks hitting the frame edge…);
   - background motion: one language from `references/techniques.md` §7c — not the same
     thing as the motion signature, not an automatic passing object;
   - background surface: from `references/techniques.md` §7d (gradient, glow, texture,
     ≥ 2 layers) — never flat;
   - object rendering style: one family from `references/techniques.md` §7e;
   - photo/video assets: source — user photo, `scripts/image-gen.py`, or licensed stock —
     agreed with the user, with a shot list per round;
   - transitions: chosen per boundary; effects only where the cut needs them, never a
     fixed count or mandatory 3D;
   - one special moment: where the most expensive effect is used, once.
2. **No starter, no inherited skin.** There are no starter HTML files. The architecture
   in `references/architecture.md` describes mechanics (stage, camera rig, timeline,
   determinism) — not a look. Build the DOM, class names and helpers for this film.
3. **A reference gives rhythm, not skin.** Take duration per shot, transition types,
   attention hierarchy, energy and gesture language. Never take palette, fonts, textures,
   layouts, ornamental shapes, sentences, scene order or signature moments. “Make it like
   this” means “as energetic as this”, not “coloured like this”. Copying a reference's
   skin is a violation even when the user supplied it — say so in one sentence and offer
   a version that comes from the topic.
4. **Different from previous projects — skin AND skeleton.** Two films differ in at
   least three of: palette, font, background language, motion signature and visual
   mechanism. New colours over an old scene sequence is still a template. Never open old
   project folders for “examples”; inherit only the rules in this skill.
5. **The background follows the theme; dark is not the default.** Choose the background
   language from the topic — light gradients, soft colours, colour blocks, paper, photos
   or dark — deliberately, and write the choice in the style brief. The setting is never
   static: background movement is always present (§7c), and the background colour may
   change when the segment's mood or topic changes or when the action triggers it (toggle
   turned on, object covers the lens, icon expands to fill the frame). Each change needs
   a visible trigger (wipe, object, UI action, push to a colour field, cut on tap) — never
   a reasonless cross-fade that feels like a slide change. Never leave the background one
   solid colour because it was not considered.
6. **Free expression.** The laws lock STRUCTURE (not slides), CONTRAST (readable text) and
   NEWNESS (not repeating another project), not expression. Rich gradients, light, 3D,
   depth, texture and bold colour are encouraged when they fit the topic. The only
   forbidden things are the cheapest defaults repeated: a sweeping flat beam, a thin
   flashing line, a flat background, another project's skin. When two choices both
   satisfy the law, choose the bolder.
7. **What may be shared across all jobs:** anti-PPT laws, camera-rig mechanics,
   determinism, asymmetric in/out rhythm, minimum text size.

### Visual direction examples (inspiration only — never a menu)

`bits-video-produksi: references/gaya-explainers.md` lists 8 axes and 24 example
directions (paper collage, newsroom, white catalog, vintage archive, continuous world,
jointed stage, blueprint, retro terminal, wood workshop, paper diorama, ceramic studio,
chalkboard, vinyl toy 3D, sports data broadcast, street documentary, risograph pop,
accordion fold, watercolour botany, night lab, museum vitrine, kitchen, tabletop
miniature, living map, pure typography). Use them as thinking material, combine two, or
invent a direction that is not listed; never copy a row as a template. The direction must
come from the topic and include one mechanism that only fits this topic.

## Law #4 — Live text, a submissive background

Typography and contrast decide whether a film feels professional. Avoid: every title in
ALL CAPS at weight 800 in the centre, entering the same way over a background as bright
as the letters. Use sentence case at weight 500–600, clear emphasis on keywords
(highlight words only if the style brief chooses it — a pill + star belongs to one
project, never a house style), punctuation only where meaning or rhythm needs it, and
vary size, direction and position between scenes. The background stays darker or lighter
than the text: under text, luminance ≤ 25% or ≥ 80% (test in grayscale). Full guidance and
code: `references/techniques.md`.

Keep the frame's text to at most two levels: one large number or sentence plus one world
label. Put annotations inside the world or attached to the object they describe. Text
inside a framed object (chip, badge, tag, sticker, card) is centred on both axes by glyph
ink box, never by a fixed offset or `padding-top` hacks; measure it from the rendered
frame (`scripts/chip-centring.py`). Every glyph stays inside the safe box from
`bits-video-produksi: references/aturan-bersama.md` §11 (4% edge; portrait box 13% top,
20% bottom, 5% sides; action rail below 55% at 88% right; read line 28% from bottom;
landscape title-safe 10%). `qc/geometry_gate.py` checks these numbers.

## Workflow

Follow this order. Do not jump to code before the earlier steps are settled.

### 0. Confirm type, ratio, duration and sound

Ask once (use the host's question mechanism or a numbered list) for anything the brief
leaves open: job type (default kinetic typography), orientation (default 9:16), duration,
VO (generate with Gemini TTS, user recording, or none), music (make, user file, or none).
Record the answers in the project note; do not ask again later.

- Default orientation is **9:16 `1080×1920`, 30 fps**; 16:9 only when the user names
  YouTube/landscape/16:9.
- Voiceover and music are separate decisions. If the user has no preference and there is
  narration to read, generate the VO with Gemini TTS when `GEMINI_API_KEY` is available
  (`scripts/tts-gemini.py`), following
  `bits-video-produksi: references/aturan-bersama.md` §4 (one approval of the script
  before TTS — `bits-video-produksi: references/aturan-bersama.md` §10; if the user has
  already approved the script here, that is the approval).
- If VO is recorded by the user, build with reading timing first and re-time after the
  recording arrives (see `references/voiceover.md`).

### 1. Script and voiceover

Write `script.txt` (clean narration, no `[Hook]`/`[Inten]` labels in TTS input; labels
only in the planning view, never sent to TTS). Keep to the duration budget: roughly 2.5
Indonesian words per second of speech, about 30–45 words per 15 s block; the cap from §2
decides the maximum. Show the script and the visual direction (style brief, palette
sources, type preset, Three.js role) to the user before producing assets; after approval,
generate `audio/voiceover.wav`, run ASR (`scripts/asr-words.py`) to write
`audio/words.json` (`{vo_delay, segments:[{start,end,text,words:[{word,start,end}]}]}`),
then `node scripts/make-cues.mjs` → `audio/cues.js` (`window.CUES = {voDelay, dur,
segments:[{start,end,text,words:[{w,t,e}]}]}`). Never retype timings by hand; every
scene reads the cues or `words.json`.

If the user supplies a reference video, read it for rhythm only (Law #3), never for skin
or scene order.

### 2. Assets and fonts

Gather logo, photos, product screenshots, video clips and the reference first. If an
image is missing, either generate it with `scripts/image-gen.py` (fictional faces only,
never a real person) or choose a direction that needs none. Every font family is
downloaded from Google Fonts into `assets/fonts/` (verify > 10 KB) and referenced from
there; the eight registers in `references/type-presets.md` are the starting points.

Example scoring of visual direction elements: one visual mechanism per key point, no
repeated “big word in the centre” for every beat; no template default (a corner label in
every beat, a rule at the same y, one accent card behind every keyword) unless the topic
asks for it.

### 3. Timeline and architecture

Choose the visual direction and write the style brief at the top of `index.html`:
materials, composition, motion language, typography preset, palette with sources,
background language per segment, signature motion, special moment, Three.js scene role.
Write the beat table (cues/words → scene, text, visual response) before styling.
`index.html` is the whole design and the only entry point:

- Set `window.BITS_TYPE_PRESET = '<key>'` (or `custom` + `window.BITS_TYPE_CUSTOM`)
  in `<head>`, above the script that uses it. Copy `qc/type-presets.json` from this
  skill's `qc/` and run `python3 qc/type_gate.py`; it fails until the preset is valid and
  all three families resolve in `@font-face` in `index.html` (with files in
  `assets/fonts/`) or a Google Fonts link.
- Load Three.js and render at least one real scene (`new THREE.WebGLRenderer`,
  `THREE.Scene`, `THREE.PerspectiveCamera`, scene objects updated from the timeline).
  `python3 qc/three_gate.py` fails until actual Three.js usage exists; comments do not
  count. Keep text measured by the gates as DOM text (`[data-qc]`).
- Keep one paused GSAP timeline (`window.__timelines['main'] = gsap.timeline({paused:
  true})`), registered for the renderer. Clip windows use `data-start` and
  `data-duration`; all motion is deterministic (Law #2). Expose
  `window.OPENER = {tl, DURATION, seek(t)}` for `scripts/snap.mjs` and
  `scripts/export-frames.mjs`.
- DOM text that carries meaning gets `data-qc` (`display`, `readable`, `caption`, or
  `deco`/`background`/`bleed` for paint that may bleed). Geometry gate reads these roles.
- Documentation of the architecture and its reasons: `references/architecture.md`.

### 4. Build the scenes

Follow the recipes in `references/techniques.md` (split per letter, directional motion
blur, 3D pan per word, transition menu, UI mockups, video layers) and the craft rules in
`references/kurva-gerak.md` (curves per role, velocity continuity, carrier contract,
review flags). Recipes are tools, not a shopping list: use what the topic demands. Vary
composition, camera, typography scale and transitions across beats (`GUIDE.md` principles
of §14 catalogue apply).

### 5. Verify frames visually and by gates

You cannot watch video; you can only see frames. Capture 6–20 key seconds (start of each
scene, text reveal, transitions) with `scripts/snap.mjs` (puppeteer, `file://`, no
server), assemble a contact sheet and judge it like a director: cut-off text, overlap,
text before the camera settles, still feels like slides? Fix and capture again. Do not
render all frames to check — full render is only for MP4 export. With no Node, open
`?debug=1`, scrub, screenshot.

### 6. Export MP4 and run gates

Write `index.html` as a single file with inline CSS and JS; local module scripts are
blocked on `file://`, so libraries come from vendored files or CDN and assets are
relative. `scripts/export-frames.mjs` renders each frame with puppeteer to PNG and muxes
audio with ffmpeg into `output/<slug>.mp4` (30 fps, H.264 + AAC, < 20 MB). Never drop
frames; `index.html` must still play by double-click.

Make sure no stale server is serving another project before export: check the port with
`ss -tlnp` and its cwd (`readlink /proc/<pid>/cwd`); if it is not this project, stop it
and serve this folder. After rendering, prove the frames came from this project (compare
a frame against another video with MAE; match < 5 means another project's frame) and
check the rendered text. Never trust a worker's “render complete” without proof.

**6c. Audio mix.** Use the two-stream split from `references/techniques.md` §10 (VO
stream duplicated with `asplit=2`; avoid duplicate `[vo]` labels, which silently drop the
VO) and verify VO exists in the raw audio before encoding.

**6d. Check the finished file before writing publish.** Copy `qc/` from this skill into
the project, fill `qc/sync-cases.json` (one `{"text", "t_vo"}` per keyword drawn), then
run:

```bash
python3 qc/type_gate.py             # preset chosen + resolvable (fails until set)
python3 qc/three_gate.py            # a real Three.js scene is rendered
python3 qc/cues_gate.py             # cues table: word order + tail = CUES.dur
python3 qc/sync_gate.py             # keyword at its word, not before (needs cases)
python3 qc/geometry_gate.py         # safe area, rail, read line, cap height, collision
python3 qc/safe_band.py             # safe box 9:16 (or: python3 qc/safe_band.py 16x9)
python3 qc/cek.py output/<slug>.mp4 # blackdetect + freezedetect + loudness
```

- `type_gate.py` fails until `window.BITS_TYPE_PRESET` is a valid register (or `custom`)
  with three distinct, resolvable families and valid `capRatio` data.
- `three_gate.py` strips comments and fails until the page loads Three.js and builds a
  real renderer/scene (`THREE.WebGLRenderer` / `THREE.Scene` / `THREE.PerspectiveCamera`).
- `sync_gate.py` and `geometry_gate.py` read the page in a headless browser
  (puppeteer/puppeteer-core + Chrome; `BITS_BROWSER=/path/chrome` if needed), `seek()`
  via `window.OPENER.seek` like `scripts/snap.mjs`, twice plus a rAF for card reprints.
  Sync cases live in `qc/sync-cases.json` — one `{"text", "t_vo"}` per keyword drawn,
  `t_vo` in voiceover seconds; an empty file is refused (a gate that checks nothing is
  not a gate). Findings are advisory: fix the scene, or write the reason beside the beat.
  `--report` prints findings without failing; `--samples N` and `--deco` are available on
  the geometry gate.
- `cek.py` fails on a black span ≥ 0.5 s, a frozen span ≥ 1 s, or a mix outside
  [−17, −14] LUFS / true peak > −1 dBTP. Each finding prints its measured number. Fix a
  freeze with real motion (grain dies in H.264 quantisation); fix loudness with an
  audio-only pass (`-c:v copy -af volume=<dB> -c:a aac -b:a 192k`), never a re-render.
  Without that pass, do not write `publish.txt`.

### 7. Publish copy — `output/publish.txt` is required

Write the caption; there is no generator and caption writing is part of the job. Before
writing, measure the file — never invent header numbers:

```bash
ffprobe -v error -show_entries \
  stream=codec_name,width,height,r_frame_rate,channels:format=duration,size \
  -of default=nw=1 output/<slug>.mp4
ffmpeg -hide_banner -i output/<slug>.mp4 \
  -af loudnorm=print_format=summary -f null - 2>&1 | \
  grep -E "Input Integrated|Input True Peak"
```

Check every number in the caption against `script.txt` — a number never spoken in the
video is a false claim in front of the user. Do not overwrite an existing `publish.txt`
without reading it first; it is the only file that may have been edited by hand.

The header is 7 lines (`# PROYEK`, `# VIDEO`, `# DURASI`, `# JUDUL`, `# CHANNEL`,
`# STATUS`, `# UPDATE`); `# STATUS` enum is `SIAP` | `PERLU-REVIEW` | `BELUM-ADA-VIDEO`,
and only `SIAP` exactly plus an approval note in `# UPDATE` enters Buffer. Caption length
30–45 kata (words), 5–8 hashtag, CTA and AI/music attribution bans — follow
`references/publish.md` and the normative
`bits-video-produksi: references/aturan-bersama.md` §5–6. Those are form requirements,
not suggestions.

### 8. Clean only what revisions do not need

Revisions usually arrive after delivery, so the default is to keep everything that a
revision can reuse. Delete only files that are neither re-read by any revision nor
needed to prove the work, and only when one command can rebuild them. When in doubt, keep
the file and mention its size in the closing message; the user decides.

| Category | Example | Action |
|---|---|---|
| Replaced intermediate | `audio/mix.wav` when `mix-norm.wav` is used; `work/frames/` after MP4; empty asset folders | Delete without asking |
| Rebuildable in one command | `audio/music.wav` (`make_music.py`), `node_modules/` (`npm i`) | Delete only if the user will re-render; ask first when unsure |
| Cheap non-recoverable | `audio/voiceover.wav` (TTS quota + intonation), `audio/words.json` | **Never delete** |
| Work tools and evidence | `scripts/*` copies, check scripts, proof frames, `README.md`, `vo-script.md` | Keep — tiny and needed for revisions |

`work/` is disposable (`references/voiceover.md` §3). Never run a broad `rm -rf` over a
folder; name files individually in the closing message so the user knows what is missing
and what a re-render will cost.

## Checklist before submitting

- [ ] Style brief (topic, palette with sources, type preset and reason, visual direction
      from the eight axes, one original mechanism, background language, motion signature,
      special moment) was written and approved BEFORE code.
- [ ] No starter placeholders (there are no starters): visual direction is composed from
      the topic; no reference skins are copied (palette, font, texture, layout,
      sentences).
- [ ] Different from the previous film: at least three of palette, fonts, background
      language, motion signature, visual mechanism.
- [ ] When the film shows a product UI: at least one live UI section assembled from the
      user's product components, not a zoomed-in still screenshot; use
      `references/techniques.md` §8 when relevant.
- [ ] Live text (Law #4): sentence case weight 500–600, clear emphasis, no automatic
      punctuation (only when changing meaning/rhythm), alternating size/direction/position
      between scenes; bold caps only in one scene. Highlight words only if the style
      brief chooses it, never as a pill + star inherited from another project.
- [ ] Background subject (Law #4): under text luminance ≤ 25% or ≥ 80%, dim; grayscale
      test shows no background as bright as the letters.
- [ ] Transitions are chosen at boundaries that need them; not every cut has an effect
      and not all effects are removed. Sweeping objects have meaning in the scene; speed,
      amplitude and pause were checked.
- [ ] Background surface from §7d: ≥ 2 layers (base + light/texture/blob), colours from
      the palette — not flat, not pure black/white.
- [ ] Object rendering style stays in one family (§7e), or changes at explicit moments.
- [ ] Photo use: source agreed with the user (user photo / generated / licensed stock),
      fictional face if generated, brand logo/text added in code, photos animated (pop,
      parallax, container) — not just Ken Burns.
- [ ] Grain is still visible in the encoded MP4 and the gradient does not band.
- [ ] Video clips are installed via `clip()` (no `autoplay`/`loop`), inside animated
      containers, source agreed with the user, folder `assets/` mentioned at delivery,
      and the second containing the clip was captured (`snap.mjs`).
- [ ] Background motion comes from §7c and differs from the previous project; no
      sideways bars/lines except for a speed/flow theme and not used in previous
      projects.
- [ ] Backgrounds move in every scene (no still backgrounds); background colour changes
      have visible triggers.
- [ ] Passed the structural restrictions (not faded sections, a visual thread persists,
      ≤ 2 text levels, motion every second, transitions vary, no starter).
- [ ] No player on screen; autoplay; loops; `?debug=1` for scrubbing.
- [ ] One main idea per film; a scene may contain several interconnected beats and
      objects.
- [ ] Camera, cuts and object motion are chosen by context; no requirement to move the
      camera in every segment. When the camera moves, the whole world follows.
- [ ] No long dead hold: a round without action gets a shot-size change (wide ↔ medium
      close-up ↔ close-up) or a slow push; camera breathing alone does not count. Screen
      labels stay outside the rig, never cropped by zoom.
- [ ] Text inside framed objects (label/tag/sticker/card/chip/badge) is centred on both
      axes, one line — measured from finished frame pixels (ink centre vs frame ≤ 2 px,
      equal top/bottom remainder), never calculated by guess.
- [ ] Directional motion blur on all incoming/outgoing text.
- [ ] Background has depth (not one flat colour) and is not busier than the subject;
      background changes are decided per segment in the style brief and, where relevant,
      happen behind a wipe or cut.
- [ ] Glow is used on objects (tiles, bars, decoration icons) — clean text title (full
      white + light drop shadow), unless the user requests otherwise.
- [ ] Display font ≠ UI mockup font; the mockup uses the original product font (claim
      concept → method → result: all text uses product UI font).
- [ ] Zero `Date.now()` / `Math.random()` in the render path.
- [ ] MP4 is at `output/<slug>.mp4`, 30 fps, **< 20 MB** (re-encode `libx264 -crf 24
      -preset slow -maxrate 2.3M -bufsize 4.6M -pix_fmt yuv420p -c:a copy -movflags
      +faststart` to a temp file then `mv`; audio copied intact; `# CATATAN ENCODE` in
      `publish.txt`).
- [ ] `output/publish.txt` exists, 7-line header, `# CHANNEL` one channel.
- [ ] `qc/type_gate.py` passes (`window.BITS_TYPE_PRESET` set, resolvable, valid
      `capRatio`) and `qc/three_gate.py` passes (a real Three.js scene).
- [ ] `qc/sync_gate.py` runs with cases filled (`qc/sync-cases.json`, one
      `{"text","t_vo"}` per keyword) — no word appears before its second;
      `qc/geometry_gate.py` has no LASTING findings (findings are advice: fix, or write
      the reason).
- [ ] `qc/safe_band.py` passes for the ratio used, and `qc/cek.py` passes on the MP4
      (zero black/freeze frames, loudness in [−17,−14] LUFS, true peak ≤ −1 dBTP).

## Delivery message

Use the form required by `bits-video-produksi: references/aturan-bersama.md` §12 — in
Indonesian — with the output path, measured duration, size and frame count, loudness,
sync and geometry results, the chosen type preset and its reason, the Three.js scene
role, the visual direction in one sentence, and any remaining caveats. Include the script
in the chat when the user must record or approve it; never describe an estimated number
as measured.

## Known traps

- **Secrets and env:** never print keys; `GEMINI_API_KEY` may be loaded by
  `scripts/tts-gemini.py` from `~/.hermes/keys` or the environment, as documented in
  `references/voiceover.md`.
- **ASR homographs:** matching a repeated word by first occurrence can grab an earlier
  token and collapse a scene range. Index repeated words from the END (`occ=-1`) for
  closings/verdicts, and assert scene ranges increase.
- **Picture and text are separate layers:** split words per span for timing, keep a
  line's width measured with the actual font; a `.wd` phrase with `nowrap` overflows in
  9:16.
- **`blurTween` and filters:** it writes `filter` on the wrapper and removes other
  filters; put colour filters on `<img>`.
- **Autoplay with audio:** browsers can block sound until a user gesture; do not show a
  “tap to start” label — start on first click/keypress.
- **LLM/vision OCR:** never trust a vision model for exact large text; measure pixels.
- **Reported “render complete” without proof:** verify frames with MAE and OCR/visual
  checks before delivery.
- **Highlights and shapes:** a pill + star highlight belongs to one project; never make it
  a house style. All emphasis decisions are named in the style brief.

## After Effects — directly through the Higgsfield bridge

With After Effects open and the Higgsfield MCP bridge connected, a stage-cartoon
direction can be built directly in AE: composition hierarchy, characters, keyframes and
render. Bridge limits, traps (null 960,540; parent to a keyframed CAM; reorder breaks
parents), per-stage CAM architecture, native rig and relay contact sheet are in
`references/ae-bridge-higgsfield.md`; helpers in `scripts/ae/bridge/`.

## Package contents

| File | Use |
|---|---|
| `references/kartun-panggung.md` | stage-cartoon direction: one stage per scene, camera ≥1.08, 96 px cut/pan, joint rig + manual transforms, raster head + local expressions, zero captions, flat palette |
| `scripts/kepala-ekspresi.py` | generated head → happy/worried/shocked + blink variants, built locally |
| `scripts/chip-centring.py` | two-axis text-centring check from finished frame pixels (output code 1 if off) |
| `references/ae-bridge-higgsfield.md` | AE bridge: boundaries, traps, per-stage CAM, native rig, relay contact sheet, handover |
| `scripts/ae/bridge/aset-svg.py`, `svg2png.cjs`, `rig-tokoh.py` | bridge assets from code → SVG + manifest → PNG 2× (puppeteer); jointed-character `ae_batch` generator |
| `references/anti-ppt.md` | read before designing a scene |
| `references/type-presets.md` | the eight registers (display + meta + accent + `capRatio`) — identical data to the other skills; set `window.BITS_TYPE_PRESET` and prove it with `python3 qc/type_gate.py` |
| `references/explainer.md` | explainer workflow and techniques; visual direction is composed from the topic, default 9:16, 16:9 only when the user names it |
| `references/architecture.md` | architecture and reasons (stage, camera rig, timeline, determinism, export) |
| `references/techniques.md` | scene and effect recipes (shot sizes §3b, grainy gradient §7d, object render styles §7e, video footage layers §9b) |
| `references/kurva-gerak.md` | craft: curves per role, velocity continuity, carrier contract, review flags — read before the timeline and when a transition feels wrong |
| `references/PREMIUM-3D.md` | built-in premium 3D recipe for the required Three.js scene: PBR materials, studio environment/lighting, subtle post, camera, headless WebGL, checklist |
| `references/roadmap.md` | where the skill is heading |
| `scripts/serve.py` | no-cache dev server (optional; Python; only when using local modules) |
| `scripts/snap.mjs` | verify: key-second snapshots → contact sheet (Node + puppeteer) |
| `scripts/vo-pauses.html` | VO pause detection in the browser (no ffmpeg needed) |
| `scripts/export-frames.mjs` | export: all frames → MP4 (Node + puppeteer + ffmpeg) |
| `references/voiceover.md` | VO flow: script → Gemini TTS → word timing → `audio/cues.js` → `saySync` → MP4 with audio; `?ratio=9x16`; loudness measurement |
| `scripts/tts-gemini.py` | TTS: `script.txt` → `audio/voiceover.wav` (payload, fallback model, quota, duration check) |
| `scripts/asr-words.py` | ASR: `audio/voiceover.wav` → `audio/words.json` per-word timings, `text_display` aligned to `script.txt` |
| `scripts/make-cues.mjs` | `audio/words.json` → `audio/cues.js` (`window.CUES`) |
| `scripts/make_music.py` | music: generative bed. **`--brief` required** — free text on the topic's mood; the brief sets scale, chord progression, timbre family, bass motion, arp density, texture, tempo and random seeds. Optional `--tempo`, `--seed`. 48 kHz stereo, needs numpy only |
| `references/imagegen.md` | image: model fallback chain (`phoenix → flux2dev → lucid → schnell → pollinations`), sizes, no real faces |
| `scripts/image-gen.py` | images: `--prompt`/`--out`/`--size`/`--model`, always PNG, logs models and attempts to `work/image-meta.json` |
| `references/publish.md` | publish: `output/publish.txt` shape, `ffprobe`/`loudnorm` commands for headers, platform caption hints, skeleton ban |
| `qc/type_gate.py` | TYPE: fails until `window.BITS_TYPE_PRESET` is set, valid, resolvable, with valid `capRatio` data; `qc/type-presets.json` holds the shared registers |
| `qc/three_gate.py` | THREE.JS: fails until the page loads Three.js and builds a real renderer/scene (comments stripped) |
| `qc/cues_gate.py` | SYNC table: `audio/cues.js` — word order, no overlap, tail = `CUES.dur` |
| `qc/sync_gate.py` | SYNC RENDERED: headless browser, `OPENER.seek` — keyword visible at `t_vo + vo_delay + 0.10` and not at `−0.15`; cases in `qc/sync-cases.json` (empty → refuse); `--report` prints without failing |
| `qc/geometry_gate.py` | GEOMETRY RENDERED: headless browser — 4% edge, portrait box 13/20/5, rail 55/88, read line 28%, measured per-face cap height, collision cover >2%; `--samples N`, `--deco`, `--report` |
| `qc/safe_band.py` | GEOMETRY: safe box 9:16 / 16:9 from the shared rules — fails if constants drift |
| `qc/sync-cases.json` | keyword cases read by `qc/sync_gate.py` — ships empty, fill per film |
| `qc/cek.py` | FILE QC: `blackdetect` + `freezedetect` + loudness/true peak from the MP4, printing each number |
