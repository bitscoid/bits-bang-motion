---
name: bits-bang-motion
description: Builds kinetic typography (default) and explainer motion graphics in the browser — HTML + CSS + GSAP with a required Three.js scene — with results that move like real videos, not presentation slides. Every production delivers `output/<slug>.mp4` (30 fps, < 20 MB) plus `output/publish.txt`, and `index.html` as the openable source. Use when the user asks for kinetic typography, a motion graphic, an explainer/explanatory video, or compares a web animation to a PPT; or wants to render a web animation to MP4. All communication with the user is in Indonesian; every document in this skill is in English.
license: MIT
metadata:
  author: BITS
  author_url: https://github.com/bitscoid
  version: "1.22.0"
  updated: "2026-12-18"
  homepage: https://github.com/bitscoid/bits-bang-motion
---

# BITS Bang Motion — web motion graphics that are not a PPT

**v1.22.0 · MIT · [BITS](https://github.com/bitscoid/bits-bang-motion).** Derived from
[Bang Motion](https://github.com/bangtutorial/bang-motion) v1.19.0 by Bang Tutorial —
see `NOTICE` for original attribution. History of changes in `CHANGELOG.md`;
install notes in `README.md`.

This skill is for any AI coding agent (open Agent Skills format).
It contains rules and recipes for motion graphics that move like video, not like a
presentation — follow them before writing code. **Language split:** every document in
this skill is English; everything the user reads (chat, script drafts, delivery
summary) is Indonesian.

## Where the rules live

Two homes, one test. A rule any engine can violate, whose numbers are the same on every
engine, and that can be checked without opening render code lives in
`bits-video-produksi: references/aturan-bersama.md`; this skill points to it and never
copies it. Everything else — engine, code shape, script names, library traps, per-job
recipes — lives here. The test and the complete map:
`bits-video-produksi: references/pembagian-aturan.md`.

The two BITS job types are defined in §13: **kinetic typography (default)** and
**explainer**. Visual direction is free and composed per film from eight axes (§14 and
`bits-video-produksi: references/gaya-explainers.md`); there are no starter files and
no fixed style menu. The eight type presets are the same data as the other three BITS
skills (§8) and are selected through a required variable + gate (`qc/type_gate.py`).

## Never split this workflow across agents

Execute every stage in one session: concept, script, assets, sync, render, QC.
Do not hand a stage to a subagent, task tool, or another agent — the cue table,
the timeline, and the QC numbers have to stay in the same context. On an
orchestrated host, this workflow is the orchestrator's own work, not a delegation
tasks. The one exception is looking at an image: if the main model cannot see it,
delegate that single call and keep every decision informed.

## Vision routing

Asset analysis, reference-frame reading, and QC contact sheets all need the
model to open an image. Route the call by what the model can actually do.

1. **Try it directly first.** The main session reads the image itself. Most runs
   stop here.
2. **Recognize the failure.** Empty `content` with no tool calls, a reply saying
   it cannot see the image, or a placeholder such as `[image omitted: ...]` all
   mean *no vision* — whatever the model list claims.
3. **Then delegate once.** Hand that single image call to the `vision` subagent
   and use its text answer. Do not pick a model yourself and do not retry it
   play model.
4. **Never loop.** One direct attempt, one delegated attempt. If both fail, ask
   the user for a text description.
5. **Vision is not final proof for large text.** A vision model can be misread big
   type while the pixels are right (measured: a board reported as "NEAREST"
   with a correct DOM box). Final proof is a pixel count of the text color in
   the coordinate band (`scripts/chip-centring.py`), not the model's word.

What stays in the main session: writing, timing, scene code, rendering, and
every QC number. A subagent returns a *description*; the decisions built on it
are still yours.

## Project structure — one form for all films

Each project follows the BITS `struktur-proyek-video.md` workflow. In summary:

```
<slug>/
  index.html | render.py     kode
  script.txt                 naskah (bukan naskah.txt)
  audio/                     voiceover.wav, music.wav, words.json, cues.js
  assets/                    font, gambar, bahan
  output/                    SATU-SATUNYA tempat <slug>.mp4 dan publish.txt
  qc/                        skrip pemeriksa (salin dari qc/ skill ini)
  work/                      berkas antara; aman dihapus
```

Full form rules are in `bits-video-produksi: references/aturan-bersama.md` §1–3; The numbers in this skill are a summary, and the file wins if they are different.

`output/` is the only place where finished films are located. Show scheduler, video counter and checker
completeness do not read anywhere else. Lowercase English file name: `voiceover.wav`,
`script.txt`.

The form of the slug, its length, and the rule "always new folders, don't reuse old projects" are
BITS rules, not this skill rule: `bits-video-produksi: references/aturan-bersama.md` §9.
Read before creating a project folder — there's also something to do if the folders are similar
already there.

## Prerequisites — browser only

Mandatory deliverable: **MP4** on `output/<slug>.mp4` (30 fps, < 20 MB) plus
`output/publish.txt`. `index.html` remains submitted as a possible source
opened — for watching, scrubbing, and revising, not as a final product.
Since MP4 is mandatory, Node + puppeteer + ffmpeg is **also mandatory**, not optional:
`scripts/export-frames.mjs` renders frames, ffmpeg combines and memux
audio. If one of them is missing, it's a blocker: ask the user to install it
(`winget install Gyan.FFmpeg` / `brew install ffmpeg`, then `npm i` for
puppeteer) — don't submit the screen recording as a final MP4, because it can
drop frame. `index.html` should still be able to be watched without `npm install`.

**ffmpeg is mandatory because MP4 is mandatory.** Check first (`ffmpeg -version`); if there isn't,
install it first — without ffmpeg there are no deliverables. Still have other work tools
path without ffmpeg:

| Needs | With ffmpeg | Without ffmpeg |
|---|---|---|
| Synchronous VO (sentence/paragraph boundaries) | `silencedetect` | `scripts/vo-pauses.html` — open in browser, select audio, copy `SEG`/`PARA`; the results are exactly the same (Web Audio, no install) |
| Audio duration/format | `ffprobe` | number `DUR` from vo-pauses.html; browser play wav/mp3/m4a/ogg directly |
| Export MP4 | **required**: merge PNG from `export-frames.mjs`, mux audio, encode < 20 MB | no MP4 → blocker; ask the user to install ffmpeg (`winget install Gyan.FFmpeg` / `brew install ffmpeg`) |
| Study the reference video (extract frames) | `fps=` + `tile=` | ask the user to send a screenshot at a key second, or open the video in a browser and take a photo at a certain second |

Without ffmpeg the workflow can still run until VO syncs; who stopped
just submission.

## Fixed specifications

| Parameters | Value |
|---|---|
| Orientation + boundary (`MAX_DUR`) | **9:16 ​​`1080×1920` → 60 sec** (Reels/TikTok/Shorts) · **16:9 `1920×1080` → 300 sec** (YouTube). No references and no user answers → **9:16**. 16:9 only when the user calls |
| Duration | VO + ~1 sec lead-in + ~1.5 sec tail, rounded up. Tails are already counted in `CUES.dur`; do not add a second tail on the page |
| Frame rate | 30 constant fps; number of frames = duration × 30 |
| Format | MP4, H.264 (high) + AAC stereo |
| File size | **< 20 MB required** (BITS CEO Dec 5, 2026) — encode recipe in checklist below |
| Loudness | mixed so I ∈ [−17, −14] LUFS, true peak ≤ −1 dBTP. Measured from the finished MP4 (`qc/cek.py`), not from the VO |

The figure above is a summary of `bits-video-produksi: references/aturan-bersama.md`
§2–3; The file wins if it is different.

## Player — none, autoplay, loop

Default deliverable: **without any panel/player on screen**, straight away
plays when opened, and restarts when finished (`onComplete →
play(0)`; if there is sound, the audio is repeated). Hidden control: R reset,
Space pause. The scrub/jam panel only appears with `?debug=1` (review tool),
and `?clean=1` holds autoplay for export. Is there sound? Try `play()`
direct; if the browser is blocked, hold it at frame 0 and start clicking
first — without the “tap to start” text. This behaviour is baked into the architecture; there is no starter file.

## Structural restrictions — mechanically inspectable PPT tests

Other models (and you, if you are tired) will fall into this pattern even after reading
law below. Before submitting, check the CODE, not feelings:

1. `grep -c "class=\"scene\"\|<section" index.html` — if ≥ 3 scenes
   in the form of `<section>` which is turned on and off with `autoAlpha`/opacity
   → that's a slide deck. The scene must change because the WORLD/CAMERA moves
   (camera moves, whip to another angle, push-through, background changes),
   not because the section is faded. Valid exceptions: **stage cartoons**
   (`references/kartun-panggung.md`) uses a cut/shift of 96 px horizontally / 72 px
   vertically between stages
   — yes, because each live stage is full (≥10 objects in action), right
   faded still image.
2. There is a visual thread that persists: one subject (continuous action) OR
   a collage/paper/white world that the camera explores (cartoons, photos,
   catalogue, sketches). Full-bleed photos alternate without a shared world →
   PPT. One picture + one sentence per scene, alternating each scene →
   still a slideshow even though the camera is moving: each scene has 3–5 elements
   enter incrementally per phrase (explainer.md “One scene = 3–5 elements”).
3. Per scene count text nodes: eyebrow/kicker + title + body/credits = 3
   level → PPT. Maximum two: one large number/sentence + one world label.
   Kicker/eyebrow scenes ("01 — FEATURES", "02 — KITCHEN") PROHIBITED — no
   steps & step titles must not be drawn in the frame (CEO BITS 6 Dec 2026,
   more professional and modern results). Also NOT the channel/category name
   (\"BITS Style\", \"Shirt Care\"): ID text is prohibited within the frame
   (CEO Nov 30, bits-video-produksi rules). The frame contains only world content
   scene.
   Document/stamp/date block contains ≤ 3 short rows of counted objects,
   not text level.
4. Ken Burns (scale 1.0→1.05 in photo) as the only movement → PPT.
   The motion per second must come from the BACKGROUND MOTION LANGUAGE selected in
   style brief from menu `techniques.md` §7c (camera breathing in background
textured, moving gradients, floating blobs, live grains, washes
   light per segment, large shapes slowly rotating, particles rising, grid
   breathing, shifting ghost text, Ken Burns + parallax…). Bar/line/
   pieces that pass to the side ("lane", "range", "streak", rain
   horizontal particles) HAS BEEN used in two consecutive projects under the name
   different — it's not the default; only if the theme is speed/flow,
   and cannot be two projects in a row.
5. Transition just fade + scale bump + light leak in all cuts → PPT template.
   Whip to another corner, cut to instruments (map/speedometer/profile), push-through.
6. **No starter template.** Build the film from the architecture and the topic; never copy a starter or a previous project's rig. Copying one is a template even if the text and colours change.

7. **Miniature is a slide.** Camera zoom < 1.08 so the house is as big as mom
   fingers and empty ground fill half the screen → PPT even though everything is moving.
   The world is broken up into frame-sized stages, not one big map
   explored (`kartun-panggung.md` Law 1).


Failed by just one point → overhaul before showing to user.

## Types of work covered

This skill serves the two BITS job types defined once in
`bits-video-produksi: references/aturan-bersama.md` §13. Both use the same narrated
pipeline (VO + word timing + captions); there are no other job types.

| Type | Typical duration | Characteristics | Recipe |
|---|---|---|---|
| **Kinetic typography** — DEFAULT | 15–60 sec | the text is the subject; split per word/letter; rhythm follows the audio | `references/techniques.md` + `references/type-presets.md` |
| Explainer / video explanation | 30–60 sec (9:16) / 30–90 sec (16:9) | sourced facts, entities on screen, changing points of view | `references/explainer.md` |

Kinetic typography is the default: when the user does not name another type, make kinetic
typography. Opener/promo, bumper/ident, intro/outro and title/lower-third are removed from
BITS — do not produce them.

Duration limits come from `bits-video-produksi: references/aturan-bersama.md` §2:
**9:16 max 60 sec, 16:9 max 300 sec**, following the voiceover (VO + ~1 s lead-in +
~1.5 s tail, rounded up); the typical range above is a comfortable range, not a limit.

Visual direction is not a fixed style. It is composed per film from eight axes (materials,
composition, motion language, typography, colour/light, depth, rhythm/edit, sound) with
one original mechanism born from the topic — §14 of the shared rules and
`bits-video-produksi: references/gaya-explainers.md` (a catalogue of examples, not a
menu). There are no starter files: start from `references/architecture.md` and the topic.

## Explainer and characters: read before deciding on shot

For the stage-cartoon direction (flat educational cartoons with characters), or revisions that feel like slideshows/miniatures, read
`references/kartun-panggung.md`: one stage per scene, zoom 1.08–1.95,
continuous within the stage and cut/shift 96 px between them, joint rig with
manual transform, zero captions, bright flat palette. Differentiate sentences, visual beats,
framing, and stage changes. To build it directly in After Effects, read
`references/ae-bridge-higgsfield.md`. These guidelines are starting points; font examples, scene counts and effects are not a universal recipe.

## Law #1 — It's video, not slides

The most common disease: the model arranges scenes like slides — title + sub-header
+ body copy + row of badges. It will immediately read "PPT" and will be rejected.

The hard rules:

- **One short sentence + at most one main object per scene.** No kicker ("01 — FEATURE"), sub-heading, caption paragraph, feature chip/badge, or technical metadata (package name, long URL). Chips, buttons and labels that are part of the product UI being demonstrated do not count as extra text.
- **New information = new visual response.** In the explainer, change the state/action
  in the same world if they are still related; Changing sentences does not require changing shots.
- **A list of points becomes a visual response, not three automatic tiles.** Choose the method from the topic (one feature demonstrated, state change, objects transform, cards shuffled, grid tiles…); two consecutive films do not use the same method.
- **The scene must be live.** The camera may stay still while the object brings action.
  Move the camera to follow or reveal something; don't rely on it
  fade/slide text over a still background, or repeat pan/zoom across segments.
- **"Zoom in-out" = shot size, not camera breath.** When the video feels static or
  the user asks for zoom, the camera gets closer to the element that is telling the story (medium close-up
  / close-up) then back to wide following the fill beat; breath a few percent almost
  invisible (`techniques.md` §3b).

Read `references/anti-ppt.md` BEFORE designing the scene — it contains a list
actual violations and their corrections.

## Law #2 — Deterministic or dead

There is not a single line that reads the system clock. All visuals are functions
pure from `tl.time()` (GSAP timeline time): spectrum, running numbers,
particles, camera vibrations (high frequency sine, not `Math.random()`),
the position of the "flowing" object (tween DISTANCE, not accumulated velocity per
frames). The consequence: accurate scrubs like the After Effects timeline, and
Frame-by-frame rendering to MP4 produces identical images every time.

## Law #3 — Direction is born from the topic, not from a template or a reference

A common failure: the look of the previous film comes out again — same palette, same
font, same background, same layout — because the model copies a starter or a reference.
The animation can be good and still fail: every film is about a different topic, and two
films cannot have the same face.

1. **Style brief first, code later.** Before writing code, write these lines and show
   them to the user with the beat rundown:
   - topic + three adjectives describing the feeling to leave behind;
   - **visual direction** composed from the eight axes of `aturan-bersama.md` §14
     (materials, composition, motion language, typography, colour/light, depth,
     rhythm/edit, sound) + **one original mechanism** born from this topic;
   - palette: one main colour FROM the brand/theme, one background colour, one accent —
     state the hex AND source of each; colours not from the brand are marked
     "derived: reason";
   - typography: pick a register in `references/type-presets.md` (display + meta +
     accent, weights and `capRatio`) and set `window.BITS_TYPE_PRESET = '<key>'` in
     `index.html` (`custom` + `window.BITS_TYPE_CUSTOM` is valid when no row fits);
     state the reason in one sentence. Do not keep a default;
   - **fonts are always downloaded from Google Fonts to the project's `assets/fonts/`**
     — no machine-installed fonts, no built-in font catalogue. Every family the film
     uses is downloaded once and referenced from there (`@font-face` in `index.html`,
     plus Google Fonts link is accepted by the gate), and each file must be > 10 KB
     (below that is an HTML error page). Never use `src: local(...)`;
   - text emphasis: no word highlight, or one highlight form named in the brief —
     highlighting is optional, never a default;
   - background language per segment from the axes/§14 examples — a light theme is not
     the default, dark is not the default; choose from the topic;
   - motion signature: one repeated movement type as identity (object wipe, 3D roll per
     word, flying paper, drawn lines, colour blocks hitting the frame edge…);
   - background motion: one language from the list in `references/techniques.md` §7c —
     not the same thing as the motion signature, not an automatic passing object;
   - background surface: from `references/techniques.md` §7d (gradient/glow/texture,
     ≥ 2 layers) — not flat;
   - object rendering style: one family from `references/techniques.md` §7e;
   - photo/video assets (if used): source — user photo, `scripts/image-gen.py`, or
     licensed stock — asked of the user, with a shot list per round;
   - transitions: choose per boundary; effects only where the cut needs them, never a
     fixed count or mandatory 3D;
   - one special moment (where the most expensive effect is used, once).
2. **No starter, no inherited skin.** There are no starter HTML files. The architecture
   in `references/architecture.md` describes mechanics (stage, camera rig, timeline,
   determinism) — not a look. Build the DOM, class names and helpers for the film.
3. **Reference = rhythm, not skin.** From a reference video take: duration per shot,
   transition types, attention hierarchy, energy, gesture language. Do NOT take palette,
   fonts, textures, layouts, ornamental shapes, sentences, scene order, or signature
   moments. "Make it like this" means "as energetic as this", not "coloured like this";
   "use style X" means a direction, not a scene sequence. Copying a reference skin is a
   violation even when the user supplied it — say so in one sentence and offer a version
   that comes from the topic.
4. **Different from previous projects — skin AND skeleton.** Two films should differ in
   at least three of: palette, font, background language, motion signature, visual
   mechanism. New colours over an old scene sequence is still a template. Do not open old
   project folders for "examples"; inherit only the rules in this skill.
5. **The background follows the theme — dark is not the default.** Background language
   follows the topic: light gradients, soft colours, colour blocks, paper, photos, or
   dark — choose deliberately and write the choice in the style brief.
   **The setting is never static.** There is always background movement (§7c), and the
   background colour MAY change whenever the segment's mood/topic changes or the action
   triggers it (toggle turned on, object covers the lens, icon expands to fill the
   frame). Changes need a visible trigger (wipe, object, UI action, push to colour field,
   cut on tap) — not a reasonless cross-fade that feels like a slide change — and the
   background is never left one solid colour merely because it was not considered.
6. **Free expression.** The laws lock STRUCTURE (not slides), CONTRAST (readable text),
   and NEWNESS (not repeating another project) — not expression. Rich gradients, light,
   3D, depth, texture and bold colours are encouraged when they fit the topic. The only
   thing forbidden is taking the cheapest default and repeating it: a sweeping flat
   beam, a thin flashing line, a flat background, another project's skin. When two
   choices both satisfy the law, choose the bolder.
7. **What may be the same across all jobs:** anti-PPT laws, camera rig mechanics,
   determinism, asymmetric in/out rhythm, minimum text size.

### Visual direction examples (inspiration only — never a menu)

The catalogue in `bits-video-produksi: references/gaya-explainers.md` lists 8 axes and 24
example directions (paper collage, newsroom, white catalog, vintage archive, continuous
world, jointed stage, blueprint, retro terminal, wood workshop, paper diorama, ceramic
studio, chalkboard, vinyl toy 3D, sports data broadcast, street documentary, risograph
pop, accordion fold, watercolour botany, night lab, museum vitrine, kitchen, tabletop
miniature, living map, pure typography). Use them as thinking material, combine two, or
invent a direction that is not there; never copy a row as a template. The direction must
come from the topic and must include one mechanism that only fits this topic.

## Law #4 — Live text, submissive background

Two films with the same rig can end very well or very badly
simply because of the typography and contrast. The bad: every title is CAPITAL
ALL 800 weights in the middle, enter the same way, over the light field
a lighter white than the letters. The good: sentence case weight
500, emphasis on keywords (e.g. pill + star — that's the signature
one project, not rules; own word highlighting optional), punctuation
only if necessary, size/direction/
alternating positions, calm background below the text, changing background to follow
segment. Complete recipe with code: `techniques.md`
parts 1 and 1b. In summary:

- Sentence case weight 500–600. Bold-capitals for one emphasis scene only.
- DEFAULT WITHOUT POINTS titles, claims and short phrases — especially phrases ≤ 4 words
  and one-line sentences. Punctuation only when changing meaning or rhythm: `?`
  for real questions, point to the style of two short sentences in a row
  on purpose, `!` is very rare. The punctuation style is decided once in the style
  brief and consistent; when used, it is a separate element that appears last.
- Word highlighting (pill, underline, marker, box, color, strikethrough) OPTIONAL and
  decided on the style brief. Even without the spotlight, the sentence still has emphasis:
  word by word from dim to full, size/weight, pause, or object (icon,
  UI) which stands next to the word. When used: one shape per video,
  not mandatory in every sentence, different from other projects; ornament only if
  derived from the brand form.
- Two consecutive scenes cannot be the same in size, entry direction, and
  text position.
- **Text inside framed objects** (price tags, hang tags, stickers, cards,
  buttons, chips, badges) CENTER-aligned TWO WAYS — horizontal AND vertical. Only the middle
  horizontal = legible text sags, class misplaced. One line: text
  almost as wide as the box wraps into two left-aligned rows like the object
  slightly tilted. Squeeze `letter-spacing` first, shrink it slightly if
  still necessary; do not leave it wrapped.
  - DOM: leave mediating to the frame — `display:flex; align-items:center;
    justify-content:center`. Jangan menggeser teks dengan `padding-top`,
    `translate`, or another fixed number; it masks symptoms, not resolves them.
  - PIL/skia (`render.py`): frame size and text position calculated from INK
    letters — `font.getbbox(ch, anchor="lm")` combined per character — not from
    font line height. Stab text with fixed numbers (`y + ukuran * 0.34`)
FORBIDDEN; the results always sag and change with each font size.
  - Measure from the PIXels of the finished frame, not from the code: ink midpoint difference
    vs frame midpoint ≤ 2 px, remaining left/right and top/bottom are the same
    (≤ 4 px). Remove rounded corners and 4 px edges before measuring, otherwise
    Frame lines also count as ink. For row: `Range.getClientRects()`
    (one rect = one line), left-right difference ≤ 6 px. Not judged by eyes
    — vision calls the 12 px difference "middle".
  - Ready to use tool: `scripts/chip-centring.py <bingkai.png> x0 y0 x1 y1` (auto
    basic color detection, output code 1 if missed) and `ink_box()` in it
    to draw.
- In TEXT POCKETS (not the entire frame), the background must be DARK (≤ 25 %
  luminance) or BRIGHT (≥ 80 %), never “medium bright”. Outside
  pockets, the background should actually be rich: gradient, light, texture (§7d) — flat
  one color is rejected. Any background element (particles, shapes,
texture, lines): colors from the dark side of the palette, opacity ≤ .35 in the pocket
  text, ≤ 40 visible bright elements.
- Consider alternating dark–light if the segments do change
  mood; not a mechanical obligation.

## Workflow

0. **Get to know the types** (table "Types of work"). Explainer → open
   `references/explainer.md` and follow "Step zero" there: ONE
   questions contain style (five choices + recommendations), ratio, duration,
   sound, plus duration fence. Other types → advanced; ask only things
   really can't be derived from the brief (ratio, duration, exist
   music/VO or not), in one question.

**VO and background music are two separate questions**, not one list
   choice. Narrated videos are almost always better with a bed underneath;
   suggest **yes** music as default when there is VO. VO "generate" only
   offered if `GEMINI_API_KEY` exists — check first, don't offer later
   fell silently into silent video. Details at `references/explainer.md`
   ("Four other things", "The real limits of each option").
0b. **Write a style brief** (Law #3) and present it with a rundown. Without
   approved style brief, don't touch the code. When to ask and when
   Go directly following `bits-video-produksi: references/aturan-bersama.md` §10
   (script approval before TTS) — the reason is the TTS and ASR quota again
   shift each timestamp.
0c. **If there is VO or music, read `references/voiceover.md` before writing
   code.** The order is binding: approved manuscript → TTS/recording →
   `audio/voiceover.wav` → `scripts/asr-words.py` → **spell check vs `script.txt`** →
   `scripts/make-cues.mjs` → timeline → music bed → ducking mix → MP4. Audio is the jam;
   the script changes after the audio is created moving each tween.
   **Spell check (required, real event Dec 2):** ASR (whisper) is often wrong
   spell Indonesian words (`kayin`→cloth, `lab`→rag, `bila selap`→rinse
   wipe, `pisakan`→separate, `lembab`→moist, `putunjuk`→hint,
   `dipake`→used). After `asr-words.py`, compare EVERY word in
   `words.json` with `script.txt` tokens; fix spelling (`word`, `text`,
   `text_display`) WITHOUT changing the timing, just run `make-cues.mjs`.
   Zero overlay words may be spelled differently from the text. Without both tracks,
   skip this step and the duration remains from `DUR0`.
1. **Absorb references & brand sources.** Request screenshots/video clips
   references if any; map per shot (duration, movement, transition type,
   order of attention) — only THE RHYTHM, not the skin (Law #3). Colors, logos
   (ORIGINAL vector paths, do not redraw), fonts, and feature claims taken
from the official source of the PRODUCT being created — not from a reference, no
   from another project, not an essay.
2. **Write the beat rundown** — table `sec | scene | sentence | visual` — derived from the topic and the approved visual direction, not from a menu or a previous film. Ask the user to approve this rundown before writing code; overhauling a rundown is cheap, overhauling code is expensive.
3. **Build from architecture, no starter.** There are no starter HTML files. Copy no template; write the film's own DOM, CSS and GSAP timeline following `references/architecture.md` (stage, camera rig, deterministic seek, export contract). Set `window.BITS_TYPE_PRESET` in `<head>` to the chosen register (or `custom` + `window.BITS_TYPE_CUSTOM`) — `python3 qc/type_gate.py` fails until it is set and resolvable. Load Three.js and render at least one real scene (`new THREE.WebGLRenderer` / `THREE.Scene` / `THREE.PerspectiveCamera`) — `python3 qc/three_gate.py` fails until it exists. Keep one `index.html` with inline CSS/JS; local module scripts are blocked on `file://`, so libraries come from vendored files or CDN. Everything autoplay + loop without a player. Multi-file structure and the reason for each decision: `references/architecture.md`.
4. **Build the scenes one by one** with the recipes in
   `references/techniques.md` (split per letter + directional motion blur,
   3D pan per word, transition menu, UI mockup). Curve per role,
   speed continuity, and transition carrier contracts:
   `references/kurva-gerak.md`. Recipes are tools, right
   shopping list: use only what the concept demands.
5. **VISUAL verification, not just "road code".** You can't watch
   videos; you can only see the FRAME. Snapshot 6–20 seconds of key (initial
   each scene, when text appears, transition) with `scripts/snap.mjs`
   (puppeteer, open `file://`, serverless), organize it into a contact sheet, and
   director-like values: text cuts? overlap? text appears
   before the camera is finished? still feel like it's sliding? Fix it, shoot again.
   DO NOT render all frames to check — that's thousands of images and not
   verification; full rendering only for MP4 export (step 6) if user
   asked for it. No Node: open `?debug=1`, manual scrub, screenshot.
6. **Submit MP4, and `index.html` as the source.** What you are watching is
   `output/<slug>.mp4` (30 fps, H.264 + AAC, < 20 MB): `scripts/
   export-frames.mjs` renders each frame to PNG and then ffmpeg
   combine them and memux audio — frame drop free. `index.html` fixed
   one file that can be double clicked: CSS and JS INLINE (local module
   `<script type="module" src="…">` is blocked by CORS when `file://`), library
   from CDN, assets (icons/images) are relative in the same folder, without server/Node
   to WATCH. The no-cache server (`scripts/serve.py`) is just a WORK tool.
No player on screen (see "Player"); specify `?debug=1` for scrub.
   Full MP4 is not a checking tool — shoot key seconds with `snap.mjs`.

6c. **Mix VO + music: don't use the same stream label twice, and
   prove VO exists before submitting.** Double `[vo]` label trap (VO missing
   silence from mix) and the correct pattern (`asplit=2`) is in `references/techniques.md`
   §10 "Trap".

Mandatory proof before submission (both, not one):
   - VO vs mix correlation: the measurement procedure is in `references/voiceover.md`
     (8 kHz mono cross-correlation against `voiceover.wav`, peak at `voDelay`,
     corr > 0.99).
   - ASR on final audio WITHOUT `--script`. The `asr-words.py` script fills in
     `text_display` from the script when `--script` is given, so "100%
     match" could mean the script was just copied, not spoken. Without
     `--script`, `segments[].text` are real listening results.
   - Don't lose bed music due to extreme ducking: measure RMS
     intro (before VO) and during speech; healthy difference ±5–7 dB.

6b. **Before export: make sure the server serves THIS PROJECT DIRECTORY.** URL
   `http://127.0.0.1:<port>/index.html` could be served by OTHER project servers
   which is still alive from the previous session — the exporter then takes a video of the person
   else, mux the project's audio, and the results look reasonable right up to the frame
   checked. Mandatory check (one order, two proofs):

```bash
ss -tlnp | grep <port>            # pid pemilik port
readlink /proc/<pid>/cwd          # HARUS = folder proyek ini
```

If it's different: shut down that server, run `python3 -m http.server <port>`
   from the project folder, then repeat the check. After rendering, prove the original frame
   from this project — compare one frame with another video using MAE
   (`numpy.abs(a-b).mean()`, should be well above ~10) and large text OCR;
   MAE match < 5 means another project frame. Don't believe worker reports
   "render complete" without this proof.

6d. **Check the finished file before writing publish.** Copy `qc/` from this skill
   to the project, then run gate which reads the timestable, pages, and MP4 —
   not timeline:

```bash
python3 qc/type_gate.py             # preset chosen + resolvable (fails until set)
python3 qc/three_gate.py            # a real Three.js scene is rendered
python3 qc/cues_gate.py             # cues table: word order + tail = CUES.dur
python3 qc/sync_gate.py             # keyword visible at its word, not before (needs cases)
python3 qc/geometry_gate.py         # safe area, rail, read line, cap height, collision
python3 qc/safe_band.py             # safe box 9:16 (or: python3 qc/safe_band.py 16x9)
python3 qc/cek.py output/<slug>.mp4 # blackdetect + freezedetect + loudness
```

`type_gate.py` fails until `window.BITS_TYPE_PRESET` is set to a valid register (or `custom`) with three distinct, resolvable families and valid `capRatio` data; `three_gate.py` strips comments and fails until the page loads Three.js and constructs a real renderer/scene (`THREE.WebGLRenderer` / `THREE.Scene` / `THREE.PerspectiveCamera`). Both are part of the required gate set.

`sync_gate.py` and `geometry_gate.py` read the page in a headless browser
   (puppeteer/puppeteer-core + Chrome; `BITS_BROWSER=/path/chrome` if necessary),
   `seek()` via `window.OPENER.seek` like `scripts/snap.mjs`. Sync case
   in `qc/sync-cases.json` — one `{"text", "t_vo"}` per keyword
   drawn, `t_vo` in voiceover seconds; empty → gate refuses passage
   (a gate that doesn't check anything is not a gate). Findings are advisory:
   fix the scene, or write the reason next to the beat.

`cek.py` fails if there is a black frame ≥0.5 sec, a freeze frame ≥1 sec, or
   mix outside [−17,−14] LUFS / true peak > −1 dBTP. Number of each finding
   printed, so the improvement is also measurable: frozen → added real motion (grain
   off in H.264 quantization), loudness → fix audio only
   (`-c:v copy -af volume=<dB> -c:a aac -b:a 192k`), don't re-render.
   Without that number passing, `publish.txt` cannot be written yet.

7. **Explainer only: VO script + call to record** — mandatory closing message
   loads the complete VO script and asks the user to record/generate then send
   reset the audio to sync. Details of the manuscript form, recording instructions,
   and retime in `references/explainer.md` → “Submission”.

7b. **Write `output/publish.txt` — required, not complementary.** You do it
   write the caption; there's no generator, and that's what it does
   best captions. Before writing:

- **Measure the file first**, don't make up headers:

```bash
ffprobe -v error -show_entries \
  stream=codec_name,width,height,r_frame_rate,channels:format=duration,size \
  -of default=nw=1 output/<slug>.mp4
ffmpeg -hide_banner -i output/<slug>.mp4 \
  -af loudnorm=print_format=summary -f null - 2>&1 | \
  grep -E "Input Integrated|Input True Peak"
```

- **Check each number in the caption against `script.txt`.** That number
     never spoken video is a false claim stuck in the user's face —
     the only thing here that's really wrong, isn't the taste.
   - **Do not overwrite existing `publish.txt`** without reading it first;
     it's the only file that might be hand edited.

Caption length, number of tags, and hook length follow
   `references/publish.md` (template + number) and
   `bits-video-produksi: references/aturan-bersama.md`
   §5–6 (normative rules + reasons for each number) — that's a form requirement, not a suggestion.

8. **Clean only touching what is NOT used for revision.** Revise almost
   always comes after submission, so the default is: save. Just throw it away
   files that (a) are not reread by any revision AND (b) can be
   reproduced exactly with one command. When in doubt, save it and mention it
   the size in the closing message — the user decides, not you.

| Category | Example | Action |
   |---|---|---|
   | Replaced intermediate results | `audio/mix.wav` when `mix-norm.wav` is used, `frames/` after MP4 is finished, assets folder is empty | throw it away, you can without asking |
   | Reproducible with one command | `audio/music.wav` (`make_music.py`), `node_modules/` (`npm i`) | discard only when the user has said he will re-render; if not, ask first |
   | **Cheap non-recoverable resources** | `audio/voiceover.wav` (TTS quota + intonation changed), `audio/words.json` + **never** |
   | Work tools & value | `scripts/*` skill copy, gauge script (`framechk`/`eyechk`/`rigchk`), proof frame (`verify.png`), `README.md`, `vo-script.md` | save — size is zero and that's what revise |

Only the first category can be thrown away without asking. `work/` indeed
   disposable (`references/voiceover.md` §3). Don't sweep the folder with
   `rm -rf` broad pattern — mention the files one by one in the order closing message
   the user knows what is missing and how much re-rendering will cost.

## Checklist before submitting

- [ ] Style brief (theme, brand palette, character display fonts from Google Fonts in `assets/fonts/`, one
      background language, gesture signatures, special moments) are written and approved
      BEFORE code
- [ ] No starter placeholders (there are no starters): visual direction is composed from the topic; no reference skins are copied (palette, font, texture, layout, sentences)
- [ ] Different from the previous film: at least three of palette, fonts, background language, motion signature, visual mechanism
- [ ] When the film shows a product UI: at least one live UI section assembled from the user's product components, not a zoomed-in still screenshot; use `references/techniques.md` §8 when relevant.
- [ ] Live text (Law #4): sentence case weight 500–600, emphasis clear,
      without automatic dots (punctuation only when changing meaning/rhythm),
      alternating size/direction/position between scenes;
      bold-capitals only in one scene. Highlight words only if style brief
      choose it (not automatically in every sentence, not pill + star
      legacy of another project)
- [ ] Background subject (Law #4): under text luminance ≤ 25 % or ≥ 80 %,
dim, dark-colored background elements in text pockets; grayscale test —
      there is no background as bright as the letters
- [ ] Transition is selected at the boundary that requires; not all automatic
      limit is given effect or all effects are removed. The sweeping object has meaning
      in scene; speed, amplitude, and pause were checked.
- [ ] Background surface from menu §7d: ≥ 2 layers (base + light/texture/
      blob), colors from a palette — not flat one color, not pure black/white
- [ ] Style of rendering objects of the same family (§7e), or changing them into moments
- [ ] Photo use: photo source agreed by user (user photo / generated MCP / licensed stock), fictional face if generated, brand logo/text added in code, photos are animated (pop, parallax, container) — not just Ken Burns
- [ ] When using grainy gradient/grain: grain is still visible in the encoded MP4
      and the gradient is not comparable
- [ ] When using video: clip installed via `clip()` (without `autoplay`/`loop`), wrapped
      animated elements, source agreed by user, folder `assets/` mentioned when
      submission, and the second containing the clip has been captured (`snap.mjs`)
- [ ] Background motion is selected from menu §7c and is DIFFERENT from the previous project;
      no bars/lines crossing to the side except for the speed theme/
      flow and has not been used in previous projects
- [ ] Moving backgrounds in each scene (no still backgrounds); color change
      The background can be needed whenever it is needed as long as it has visible triggers
- [ ] Passed the structural restrictions (not faded sections, a visual thread persists, ≤ 2 text levels, motion every second, transitions vary, no starter)
- [ ] No player on screen; autoplay; loops; `?debug=1` for scrubs
- [ ] One main idea per film; a scene may contain several interconnected beats and objects.
- [ ] Camera, cut, and object motion are selected according to context; there is no requirement
      move the camera in each segment. When the camera moves, the whole world follows.
- [ ] No long hold dead: round without action a big object gets
      change shot size to elements (wide ↔ medium close-up ↔ close-up) or slow push;
      the camera's breath alone doesn't count. Screen labels outside the rig, not cropped by zoom
- [ ] Text inside a framed object (label/tag/sticker/card/chip/badge) is aligned
      center HORIZOND AND UPright, one line — measured in finished frame pixels
      (midpoint of ink vs frame ≤ 2 px, rest of top/bottom is the same), not calculated
- [ ] Directional motion blur on all incoming/outgoing text
- [ ] The background has depth (not one color
flat), NOT more crowded than the subject; change of setting is decided
      per segment in the style brief and, if applicable, occurs behind the wipe/cut
- [ ] Glow is used on objects (tiles, bars, decoration icons) — CLEAN text title
      (full white + light drop shadow), unless the user requests otherwise
- [ ] Display font ≠ UI mockup font; The mockup uses the original product font
      (claim concept → method → result: all text uses product UI font)
- [ ] Zero usage of `Date.now()` / `Math.random()` in the render path
- [ ] MP4 is at `output/<slug>.mp4`, 30 fps, and **< 20 MB** (re-encode
      `libx264 -crf 24 -preset slow -maxrate 2.3M -bufsize 4.6M -pix_fmt yuv420p
      -c:a copy -movflags +faststart` — encode ke berkas sementara lalu `mv`
      overwrite final name; audio is copied intact; `# CATATAN ENCODE` in publish.txt)
- [ ] `output/publish.txt` exists, 7 line header, `# CHANNEL` one channel
- [ ] `qc/sync_gate.py` path with case filled (`qc/sync-cases.json`,
      one `{"text","t_vo"}` per keyword) — no word appears before
      the second; `qc/geometry_gate.py` without LASTING findings (findings are
      advice: fix it, or write the reasons)
- [ ] `qc/type_gate.py` passes (`window.BITS_TYPE_PRESET` set, resolvable, valid capRatio) and `qc/three_gate.py` passes (a real Three.js scene)
- [ ] `qc/safe_band.py` passes for the ratio used, and `qc/cek.py` passes
      on MP4 so (zero black/freeze frames, loudness in [−17,−14] LUFS,
      true peak ≤ −1 dBTP)
- [ ] Has been captured at the key second (snap.mjs / ?debug=1) and viewed with
      eyes; The photo is a check tool — the full MP4 must still be submitted
- [ ] Is there sound? The page holds in the initial frame when autoplay is blocked and starts
      with sound at first gesture — never starting without sound; without
      launcher file (`.cmd`/`.bat`)
- [ ] Explainer collage: the camera has choreography (close-up → pan → zoom
      out), not just in/out elements — see explainer.md "Camera recipes
      collage: close-up → slide → zoom out". Stage cartoon: no frames with zoom < 1.08; camera only
      moving around on stage; between stages cut or shift 96/72 px
- [ ] Stage cartoon: joints rotated via manual transform proxy (none
      `transformOrigin`/`rotation` GSAP on joints, no tween `x/y`
      in the group with `translate`); each stage ≥10 moving objects; zero
      caption; the raster head has a blink + expression variant
- [ ] Build via bridge AE: CAM zeroed before parenting, all world layers
      parent to CAM, layer created back → front, keyframe the body
      in the main room, the contact sheet for each stage + master has been seen,
      closing message loads Ctrl+S + delete test comp + aerender command
      (`references/ae-bridge-higgsfield.md`)
- [ ] Explainer: closing message contains complete VO script + invitation to record /
      generate it yourself and resend the audio to be synchronized;
      `vo-script.md` is saved in the project folder
- [ ] Explainer: force, ratio, duration and sound have been asked in ONE
      questions (except those already mentioned by the user) before writing code;
duration of following the brief/VO; number of scenes follows context, not duration ÷ 6
- [ ] Default ratio **9:16 1080×1920**; 16:9 only when the user calls it
      (YouTube/screen). Without
      subtitles/captions unless requested. Reference layout (panels, subtitles)
      not copied — just the principle
- [ ] Explainer topic action/speed: one subject is present from start to finish
      end, background continues to flow, figures live in the world (subject
      flashes in front of it) — see explainer.md "Fifth force: continuous action"
- [ ] Switching viewpoints: no three consecutive scenes with
      equal angle; each fact has an instrument (speedometer, map,
      elevation profile, map race, interior, front view) — see
      explainer.md "The point of view MUST change"; breathing camera
- [ ] No text under 38 px on stage 1080 (body ≥ 44, label ≥ 38,
      credits ≥ 38; threshold = 2.5% cap height of short side — BITS figure, see
`bits-video-produksi: references/aturan-bersama.md` §11) — watched on mobile; ghost text & annotations vary, don't they
      always dotted outline/circle
- [ ] Safe box §11 is respected: 4% of each edge, plus 13% top / 20% bottom / 5%
      left-right for 9:16. `python3 qc/safe_band.py` proves the numbers
- [ ] Explainer: each person/company/place/product MENTIONED appears
      his photo in that scene (see explainer.md → "So-called entities")
- [ ] `index.html` opens directly via `file://` (double click) without
      server — inline CSS/JS, no local `src` module
- [ ] Numbers that change each frame (hour, counter) are used
      `font-variant-numeric:tabular-nums` + `min-width` so that the container
      does not change width
- [ ] Spelling `words.json`/`cues.js` = `script.txt` — zero ASR result words misspelled; timing has not changed
- [ ] Cleanup follows workflow #8: “intermediate results” category only
      who were thrown away without asking; `voiceover.wav`, `words.json`, `cues.js`,
      `script.txt`, `index.html`, MP4, gauge, and `verify.png` remain;
      discarded files are mentioned one by one in the closing message

## Submission message

The form of the message is BITS rules, not this skill rule:
`bits-video-produksi: references/aturan-bersama.md` §12 — Indonesian,
rows `Berkas`/`Durasi`/`Bingkai`/`Ukuran`/`Caption`, and blocks `Pemeriksaan`
contains **measured numbers** (LUFS, true peak, zero black/freeze frames). That line
not applicable deleted, not filled in "n/a". No numbers, no submission yet
verified.

For the explainer build, the closing message also contains the complete VO script + invitation
recording (step 7), and a list of discarded files (step 8).

## A trap that has claimed victims

The complete trap (including the one that takes the victim) is in `references/techniques.md` §10 "Traps" — read before rendering.

Additional production pitfalls 7 Dec 2026 (motor-battery; check CODE, not model/key):

1. **`API_KEY_INVALID`: rotation if keypool, BLOCK if single key.** Old copy of project `tts-gemini.py` stops loop at `API_KEY_INVALID` (considered non-quota error). In the BITS keypool some of the keys are invalid (they died suddenly on Nov 27), so add `"API_KEY_INVALID", "API key not valid"` to the `quota_style` list so that rotation continues. But if there is only ONE key (`~/.hermes/.env`), the rotation has no purpose: `400 API_KEY_INVALID` = key disabled server-side → **BLOCK and report**, don't fallback another TTS. Test `uji-kunci-tts.py` before concluding TTS is dead.
2. **Absolute x/y tween breaks the SVG group with attr translate.** Secure form of entry/exit: relative `y:'-=90'` → `y:'+=90'`. Detection: compare `getComputedStyle(g).transform` vs `getAttribute('transform')` via puppeteer inspector.
3. **SVGs without cropped width/height in portrait layout.** Only `viewBox`: content drawn as if 1080x1080 — everything below y>1080 is lost. Always write `width="1080" height="1920"` explicitly.
4. **Child elements in anim[] need an explicit opacity set.** Sub-groups that join `anim.forEach(set opacity 0)` (barFill, needle, clamp, light, fill) remain opacity 0 even though the parent scene is `tl.set(scene,{opacity:1})`. Each child needs their own `tl.set(el,{opacity:1},t)` — or take it out of anim[]. Symptom: "scene is empty even though the code is there".
5. **Vision is not the final proof for large text.** The vision model can misread large text even if the pixels are correct (happens: WORKSHOP board reports only "NEAREST" when DOM bbox is correct). Final proof: script counts color pixels (toll ±45) in text coordinate band — >1000 px means text is present.
6. **Mix ducking: VO must be IN the amix, not just be a sidechain.** Graph [music][vo]sidechaincompress then amix(full music, ducked music) makes the VO unheard of — the "correlation peak" still appears from the sidechain path, ASR 0 percent. Correct pattern: asplit=2 on VO (one branch -> amix, one branch -> sidechain), music only main compressor input: `[1:a]adelay...,asplit=2[vo][vsc]; [mus][vsc]sidechaincompress[mduck]; [vo][mduck]amix`. Companion symptoms: ASR per window produces the exact SAME text in all windows (e.g. "Thanks for watching") = whisper hallucinations over music-only audio; live VO proof only from final ASR MP4. Tool calibration: VO vs VO shift 1 sec with full correlation is near zero (decorated speech) — don't conclude VO is missing from rough correlation numbers, prove it via ASR window + peak at expected lag.
7. **Text in the camera rig is truncated when zoom > 1.2.** The `.line`/`.tag` lines in `#world` also scale; at s 1.42 the text width is 1272 px outside the frame (ink touches x=0). Solution: move `<div id="dom">` out of `#world` to level `#stage` (before grain/vignette); the text is never cropped by zoom and its position is stable in screen space. The camera MUST be clamped so that the edge of the world is not visible: `sc = max(s, W/(2fx), H/(2fy), H/(2(H-fy)), W/(2(W-fx)))` — without clamp, fy>960 shows a dark strip of the edge of the world at wide. Check correction: the `insertBefore(..., $('#dom'))` caller (bubble seeding) must also be changed when the dom moves out of the world, otherwise the page errors when loading.

## After Effects — directly via the Higgsfield bridge

When After Effects is open, the MCP bridge `ae_*` Higgsfield is connected, and the user
request animation/explainer built in AE, build directly via bridge command. Read
`references/ae-bridge-higgsfield.md`: comp framework passing one small Lottie, null
`CAM` per stage (anchor & position zeroed BEFORE parenting), illustration
from SVG-code → PNG 2× (`scripts/ae/bridge/aset-svg.py` + `svg2png.cjs`), characters
as the original jointed AE shape (`scripts/ae/bridge/rig-tokoh.py`, ±90 op per figure),
keyframe of the body part in the main room, verify via contact sheet (relay
if r2.dev is blocked). Stage cartoon laws remain in full force. Bridges don't
can save/render and can't reorder layers — mention that
and create layers from back to front. Build 10 stages ≈ 1 hour, 0 credits.

## Package contents

| File | When to read |
|---|---|
| `references/kartun-panggung.md` | STAGE CARTOON: one stage per scene, camera ≥1.08, cut/pan 96 px, joint rig + manual transform, raster head + local expressions, zero captions, flat palette |
| `scripts/kepala-ekspresi.py` | generated head → happy/anxious/surprised variant + blink, created locally (pupil & mouth detection) |
| `scripts/chip-centring.py` | two-way center verification of text on chip/badge from finished frame pixels (auto detection of base color, output code 1 if missed) |
| `references/ae-bridge-higgsfield.md` | BRIDGE: building stage cartoons directly in AE via Higgsfield MCP — bridge boundaries, traps (null 960,540; parent to keyframed CAM; broken reorder), per stage CAM architecture, native rig, relay contact sheet, handover |
| `scripts/ae/bridge/aset-svg.py`, `svg2png.cjs`, `rig-tokoh.py` | BRIDGE: illustration assets from code → SVG + manifest → PNG 2× (puppeteer); ±90 op generator `ae_batch` for one jointed character |
| `references/anti-ppt.md` | before designing the scene |
| `references/type-presets.md` | the eight typographic registers (display + meta + accent + capRatio) — same data as the other skills; set `window.BITS_TYPE_PRESET` in index.html and prove it with `python3 qc/type_gate.py` (`bits-video-produksi: references/aturan-bersama.md` §8) |
| `references/explainer.md` | when an explainer/explanatory video is requested; visual direction is composed from the topic (§14), default 9:16, 16:9 only when the user names it |
| `references/architecture.md` | when scaffolding / need the reason behind the structure |
| `references/techniques.md` | when building scenes & effects (including shot sizes §3b, grainy gradients §7d, object rendering style menu §7e, and video as footage layers §9b) |
| `references/kurva-gerak.md` | CRAFT: curve per role, velocity continuity, transition carrier contracts, review flags (POP/STUTTER/HITCH/…) — read before the timeline & when the transition feels wrong |
| `references/roadmap.md` | when developing this skill further |
| `scripts/serve.py` | dev server no-cache (optional, requires Python; only when using local modules) |
| `scripts/snap.mjs` | VERIFY: key second snapshot → contact sheet (optional, requires Node + puppeteer) |
| `scripts/vo-pauses.html` | VO pause detection in browser (replacement for ffmpeg silencedetect, no install) |
| `scripts/export-frames.mjs` | EXPORT: render all frames → MP4, only when requested (optional, requires Node + puppeteer + ffmpeg) |
| `references/voiceover.md` | VO FLOW: script → Gemini TTS → word timing → `audio/cues.js` → `saySync` → MP4 with audio; including `?ratio=9x16` and loudness measurement obligations |
| `scripts/tts-gemini.py` | TTS: `script.txt` → `audio/voiceover.wav` (payload, fallback model, quota, check duration) |
| `scripts/asr-words.py` | ASR: `audio/voiceover.wav` → `audio/words.json` per say, `text_display` aligned to `script.txt` |
| `scripts/make-cues.mjs` | `audio/words.json` →
| `scripts/make_music.py` | MUSIC: generative synthetic bed. **Required `--brief`** — free text about the mood of the topic; brief specifies scale, chord progression, timbre family (chalk/wood/glass/metal), bass action, arp density, texture, tempo, and random seeds. Optional `--tempo`, `--seed`. 48 kHz stereo, just need numpy |
| `references/imagegen.md` | IMAGE: sequential model chain (`phoenix → flux2dev → lucid → schnell → pollinations`), size complied with, prohibition of generating real faces |
| `scripts/image-gen.py` | IMAGES: `--prompt`/`--out`/`--size`/`--model`, always PNG, log models & experiments to
| `references/publish.md` | PUBLISH: `output/publish.txt` form, `ffprobe`/`loudnorm` commands for headers, caption hints per platform, skeleton ban |
| `qc/cues_gate.py` | SYNC: `audio/cues.js` — word time order, no overlap, tail = `CUES.dur` |
| `qc/sync_gate.py` | SYNCHRONOUS RENDERED: page in headless browser, `OPENER.seek` — keyword visible in `t_vo + vo_delay + 0,10` and invisible in `−0,15`; case of `qc/sync-cases.json` (blank → reject); `--report` for print without fail |
| `qc/geometry_gate.py` | RENDERED GEOMETRY: page in headless browser — 4% borders, portrait box 13/20/5, rail 55/88, line read 28%, measured per-face cap height, cover collision >2%; `--samples N`, `--deco`, `--report` |
| `qc/type_gate.py` | TYPE: fails until `window.BITS_TYPE_PRESET` is set, valid, resolvable, and `capRatio` data is valid; `qc/type-presets.json` holds the shared eight registers |
| `qc/three_gate.py` | THREE.JS: fails until the page loads Three.js and builds a real renderer/scene (comments stripped) |
| `qc/safe_band.py` | GEOMETRY: safe squares 9:16 / 16:9 from GUIDE §2 — fails if square numbers are off the mark |
| `qc/sync-cases.json` | the keyword cases read by `qc/sync_gate.py` — ships empty, fill per film |
| `qc/cek.py` | QC FINISHED FILE: `blackdetect` + `freezedetect` + loudness/true peak of MP4, the number of each finding is printed |
