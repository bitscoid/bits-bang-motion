# Architecture — project structure and rationale

Every decision here was wrong before it was right. The rationale matters more than the
snippet.

## File structure

```
project/
├── index.html              all scene markup + inline CSS/JS (single openable file)
├── script.txt              narration text, no labels
├── audio/                  voiceover.wav, music.wav, words.json, cues.js
├── assets/                 fonts, images, footage
├── qc/                     gates copied from this skill
├── output/                 <slug>.mp4 and publish.txt only
└── work/                   intermediates; safe to delete
```

For a larger film, split into the structure below. For a small film, one `index.html`
with inline CSS and JS is fine — but local `<script type="module" src="...">` is blocked
on `file://`, so libraries come from vendored files or a CDN and assets use relative paths.

```
project/
├── index.html              scene markup
├── css/app.css             colour tokens, layout, hidden initial states
├── js/three-scene.js       Three.js world (background, particles, objects, bloom)
├── js/timeline.js          the ONE place time is written (GSAP master timeline)
├── js/util.js              splitChars, blurTween (directional motion blur)
├── js/main.js              glue: stage fit, loop/render, review panel
└── tools/                  optional dev server and frame exporter
```

## Requirements before the first frame

- **No starter files.** There are no starter HTML templates; the structure above is a
  guide, not a look. Build the DOM, CSS and helpers from the approved visual direction.
- **Three.js is required.** `js/three-scene.js` (or an equivalent module inside
  `index.html`) must load Three.js and build a real `THREE.WebGLRenderer` /
  `THREE.Scene` / `THREE.PerspectiveCamera` scene. `python3 qc/three_gate.py` fails until
  it does.
- **Type preset is required.** Set `window.BITS_TYPE_PRESET` in `index.html` to one of
  the eight registers (or `custom` plus `window.BITS_TYPE_CUSTOM`); `python3
  qc/type_gate.py` fails until it is set, resolvable, and its `capRatio` data is valid.
- **Gates live in `qc/`:** `sync_gate.py`, `geometry_gate.py`, `type_gate.py`,
  `three_gate.py`, `safe_band.py`, `cek.py`, `sync-cases.json`.

## Stage — 1080×1920 (or 1920×1080), scaled to the window

```css
#stage {
  position: fixed; left: 50%; top: 50%;
  width: 1080px; height: 1920px;        /* 1920×1080 for landscape */
  transform: translate(-50%, -50%) scale(var(--fit));
  overflow: hidden;
}
```

```js
const s = Math.min(innerWidth / 1080, innerHeight / 1920);
document.documentElement.style.setProperty('--fit', s);
```

The composition must not change with window size. What was approved on a monitor must
be pixel-identical when recorded; window size only changes the display zoom.

## `#world` camera rig

```
#stage
└── #world            ← camera rig: scaled / translated by the timeline
    ├── <canvas>      ← Three.js layer (required; may be background or an object layer)
    ├── .bgfx         ← gradient overlay (blend screen)
    └── #dom          ← all scene text / UI
├── .leak             ← light leak: outside the world, topmost layer
├── .vignette, .grain
```

**Why the world wraps the canvas too:** when the camera zooms, it must zoom the
background together with the text. Zooming text alone feels fake; moving the whole world
feels like a camera. The light leak belongs outside `#world` — it is light in front of
the lens, not part of the world.

## State-driven Three.js

The Three.js scene does not read time itself. It exposes one state object:

```js
const state = {
  grid: 0, dust: 0.5, nebula: 0.6, stars: 0, tunnel: 0, flow: 0,
  camX: 0, camY: 0, camZ: 16, camRoll: 0, bloom: 0.85, shake: 0,
  heroO: 0, heroS: 1, heroX: 0, heroY: 0, heroZ: 6,
};
```

The GSAP timeline tweens those numbers; `render(t)` reads `t = tl.time()` (or the state
directly). One time source means scrub, pause and export stay consistent — WebGL has no
clock of its own.

**Flow rule:** moving objects (tunnels, particle rain) are tweened by DISTANCE
(`flow: '+=300'`), and each particle position is `(seed + flow * speed) % span`. Never
accumulate `pos += speed * dt`: accumulation breaks scrub and export determinism.

## Timeline — absolute seconds, one source of truth

- One paused master timeline: `gsap.timeline({paused: true})`, registered as
  `window.__timelines['main'] = tl`.
- All beats use absolute video seconds derived from `audio/cues.js`
  (`window.CUES.voDelay` already added when the cue is generated from `words.json`).
  Scene boundaries come from sentence boundaries in the cues.
- `seek(t)` = `tl.pause(t, false)` (events suppressed off) then re-run the camera/state
  update and render. A single `tl.time(t)` call without the follow-up update can leave
  the visual state one frame behind.
- Export scripts need `window.OPENER = {tl, DURATION, seek(t)}` (and
  `OPENER.seekFrame`/`clipsReady` when clips are present). `scripts/snap.mjs` uses the
  same contract; call `seek(t)`, wait two animation frames, then capture.

## DOM and text rules

- Text with meaning carries `data-qc="display|readable|caption"`; paint that may bleed
  past the portrait box carries `data-qc="deco|background|bleed"`. The geometry gate reads
  these roles.
- Clip visibility uses `data-start` and `data-duration`; clips only paint inside their
  window. Do not fake scene changes by fading `<section>` blocks.
- Text is split into per-word (or per-letter) spans for timing; keep line width measured
  with the real font. Never make a phrase that can wrap a single `nowrap` span in 9:16.
- Safe box and type thresholds are in `bits-video-produksi: references/aturan-bersama.md`
  §11 and checked by `qc/geometry_gate.py`; `qc/safe_band.py` asserts the constants.
- `data-duration` on the root comes from the last beat end (from the cues), never from
  the orientation cap and never padded beyond the last clip.

## Determinism and export

- No `Date.now()`, no unseeded `Math.random()` in render code. Randomness is seeded or
  precomputed once into arrays, indexed by frame.
- `window.OPENER.seek(t)` (or `seekFrame(t)`) must be safe to call in any order; scrub and
  export call it out of sequence.
- Frames render through `scripts/export-frames.mjs` (puppeteer) and mux with ffmpeg;
  `ffmpeg` is mandatory for the deliverable. `index.html` must still play in a browser
  without Node.
- A dev server (`scripts/serve.py`) is a work tool only; `file://` playback is the
  default contract for the delivered source.
