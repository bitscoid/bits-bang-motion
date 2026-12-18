# Architecture — project structure and rationale

Every decision here was wrong before it was right. The "why" part
more important than the code.

## File structure

```
proyek/
├── index.html          markup semua adegan + filter SVG motion blur
├── css/app.css         token warna, layout adegan, state awal tersembunyi
├── js/three-scene.js   dunia WebGL ber-state (latar, partikel, ornamen, bloom)
├── js/timeline.js      SATU-SATUNYA tempat waktu ditulis (GSAP master timeline)
├── js/util.js          splitChars + blurTween (motion blur berarah)
├── js/main.js          perekat: fit stage, loop render, panel kontrol
└── tools/
    ├── serve.py        dev server Cache-Control: no-store
    └── export-frames.mjs  render frame-by-frame (puppeteer)
```

Can be compressed into one file with inline CSS/JS for a small film; break into the structure above once scene > 3 (local module scripts are blocked on `file://`).

## Requirements before the first frame

- **No starter files.** There are no starter HTML templates; the structure above is a
  guide, not a look. Build the DOM, CSS and helpers from the approved visual direction.
- **Three.js is required.** `js/three-scene.js` (or an equivalent module in `index.html`)
  must load Three.js and build a real `THREE.WebGLRenderer` / `THREE.Scene` /
  `THREE.PerspectiveCamera` scene. `python3 qc/three_gate.py` fails until it does.
- **Type preset is required.** Set `window.BITS_TYPE_PRESET` in `index.html` to one of the
  eight registers (or `custom` + `window.BITS_TYPE_CUSTOM`); `python3 qc/type_gate.py`
  fails until it is set and resolvable, with valid `capRatio` data.
- **Export + gates** live in `qc/`: `sync_gate.py`, `geometry_gate.py`, `type_gate.py`,
  `three_gate.py`, `safe_band.py`, `cek.py`, `sync-cases.json`.

## Stage: 1920×1080 set, then scaled

```css
#stage{position:fixed;left:50%;top:50%;width:1920px;height:1080px;
  transform:translate(-50%,-50%) scale(var(--fit));overflow:hidden}
```
```js
const s = Math.min(innerWidth/1920, innerHeight/1080);
```

**Why:** The composition should not change due to window size. Which position
approved on 27" monitors must be identical when recorded. Window size only
change the zoom, not the layout.

## `#world` camera rig

```
#stage
└── #world            ← rig kamera: DI-SCALE/TRANSLATE oleh timeline
    ├── <canvas>      ← WebGL (latar 3D)
    ├── .bgfx         ← gradient overlay (blend screen)
    └── #dom          ← semua adegan teks/UI
├── .leak             ← light leak: DI LUAR world, lapisan paling atas
├── .vignette, .grain
```

**Why does the world wrap around the canvas too:** when the camera zooms in, it zooms in too
it has to be the text AND the background.
Just zooming in on the text layer feels fake; zooming around the world feels the camera.
The light leak actually SHOULD be outside the world: it's the light in front of the lens, isn't it
part of the world.

## State-driven WebGL

Scene Three.js knows nothing about time. It exposes one object:

```js
const state = {
  grid: 0, dust: .5, nebula: .6, stars: 0, tunnel: 0, flow: 0,
  camX: 0, camY: 0, camZ: 16, camRoll: 0, bloom: .85, shake: 0,
  heroO: 0, heroS: 1, heroX: 0, heroY: 0, heroZ: 6,   // ornamen utama
};
```

and the GSAP timeline tweaks those numbers. Function `render(t)` accepts
`t = tl.time()`.

**Why:** one time source of truth. Scrub, pause and export automatically
true because WebGL doesn't have its own clock.

**Rule `flow`:** "flowing" objects (tunnels, particle rain) are saved
as the tween DISTANCE (`flow: '+=300'`), the position of each particle =
`(seed + flow*speed) % span`. DON'T `pos += speed*dt` — that's accumulation
making scrub and export not reproducible.

## Timeline: absolute seconds

```js
tl.fromTo(chars, {...}, {...}, 8.10);   // ← angka absolut, bukan "+=0.3"
```

**Why:** scene rundown contains seconds; write the same numbers in
the code makes the sequence readable on one look, and panning one scene does not
spreads to other scenes. Provide `DURATION` constants in one place.

## Initial state in CSS, not in GSAP

```css
.hero, .line, .obj, .ornament { opacity: 0 }
```
```js
tl.fromTo(el, {opacity:0,y:60}, {opacity:1,y:0, immediateRender:false}, 8.1);
```

**Why:** with `immediateRender:false`, CSS is the one holding the state
before the tween starts — without it all elements flash in the first frame.

**TRANS that have occurred:** The initial state selector loses specificity.
`.card.ghost{opacity:.85}` beats `.card{opacity:0}` so that element
appears before the animation. Never write `opacity` in selector
which is more specific than the initial-state selector; let GSAP do the giving
final value.

## Determinism — list of prohibitions

| Prohibition | Instead |
|---|---|
| `Math.random()` in render loop | high frequency sine: `Math.sin(t*137.2)` |
| `Date.now()` / `performance.now()` | `tl.time()` is passed as the | parameter
| `setInterval` for running/typing text | tween `{i:0→n}` + `onUpdate` slice |
| accumulated `pos += v*dt` | position = function(seed, state.flow) |
| `Math.random()` during SETUP may | seed is created once on load, not per frame |

## Dev server must be no-cache

`python -m http.server` lets the browser hold long JS modules through
caching heuristic — edit "no effect", and you'll be chasing ghosts.
Always use a server that sends `Cache-Control: no-store`
(`scripts/serve.py`). The ES module doesn't run through `file://`, it's a server
it's mandatory.

## Verify vs export — two different things

- **Verify** (every batch of changes): `scripts/snap.mjs` shoots
  6–20 seconds key via `OPENER.seek(t)`; the results are seen, right?
  saved. No Node: `?debug=1` + manual screenshot.
- **Export** (only if user requests MP4): render all frames. Don't
  swapped — rendering full to “test” throws away thousands of images and doesn't
  give any assessment.

## Export to video

Do not record the screen for the final result (frame drop). Because of everything
deterministic: set `tl.time(frame/fps)` → wait 2× rAF (one for GSAP
writing styles, one for rendering loop drawing) → screenshot → repeat.
`scripts/export-frames.mjs` does it via puppeteer; combine with:

```
ffmpeg -framerate 60 -i frames/f%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 out.mp4
```

Expose `window.OPENER = { tl, DURATION }` for export scripts (and debugging
console) can control the timeline.

## Developer control panel — hidden

Don't show the player in the deliverable. Default: autoplay on opening, loop
when finished, R reset, Space pause. Panel (play/pause, scrub slider, clock
`t.toFixed(2)`) only appears with `?debug=1`; `?clean=1` = no panels and
without autoplay for export scripts. Scrub remains the primary user review tool —
they think in “Xth second” — but in the debug URL, not in the results.

## Visual verification (not optional)

After each batch of changes: open in browser, `tl.pause(); tl.time(X)` in
console for each second key, screenshot, value with heuristics in
`anti-ppt.md`. Code that runs ≠ correct scene; almost all revisions
users come from SEEING, not from error.


## Deliverable form: one file, serverless

During development, multi-file (css/, js/) + no-cache server is allowed. But that
SUBMITTED is one `index.html` that can be double clicked:

- `<style>` and `<script type="module">` are written inline. The reason is technical:
  Chrome rejects `<script type="module" src="js/app.js">` from `file://`
  (origin `null` → CORS), while the inline module can `import` from
  CDN https without any problems.
- Import map + GSAP/Three from CDN still used (requires internet, no need
  servers). Google Fonts too.
- Local assets (icons, images) simply relative path — `<img src="icon.png">`
  safe at `file://`.
- Avoid `fetch()`/XHR to local files — it is blocked in `file://`.
- Node/puppeteer is only for MP4 rendering; Don't let the user think it is a static page
  need `node_modules`. Explain that in the README. No Node: record screen
  (provided that you can drop the frame). Without Python: nothing is lost —
  The server only needs to use a local module, and a single-file deliverable
  don't wear it.
- `snap.mjs` serverless path: default `pathToFileURL(process.cwd())`;
  `export-frames.mjs` needs a server in `http://127.0.0.1:5178` (its default env).
  Other URLs can still be passed via env `URL`.

Safe inline processing: read css & js, replace tags `<link>`/`<script src>`
with its contents, make sure the JS does not contain `</script>`, then delete the folder
the source so that there are no two truths.
