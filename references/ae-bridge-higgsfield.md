# After Effects via Higgsfield bridge — building stage cartoons directly in AE

Read when the user has opened the After Effects project and the Higgsfield bridge (MCP `ae_*`)
connected, then had the explainer built **directly in AE**. Reference number of one
build stage cartoon explainer (103 sec VO, 10 stages, 20 jointed characters, 96 assets
PNG): ±67 minutes from comp master to last contact sheet, ±100 AE tool calls,
0 credits Higgsfield. Fixed force law of `kartun-panggung.md`; this document only
about HOW to build it via a bridge.

## What bridges can and cannot do

| Can | Can't (and the way around it) |
|---|---|
| `ae_build_scene_from_lottie` creates a simple comp + precomp + layer shape all at once | Large Lottie (>~60 KB) — broken: Lottie only for **frames**, fill via atomic op |
| `ae_batch` runs dozens of ops (`add_shape_layer`, `add_null_layer`, `import_image`, `modify_layer`, `set_keyframes`, `set_expression`) in one call | `apply_gradient`, `get_layer_info`, `export_frame` in batch → whole batch error; call standalone |
| `add_shape_layer` rectangle (with `roundness`) and ellipse, `{r,g,b}` color 0–1 | Path/polygon/star, stroke, gradient on shape → draw as SVG outside, render to PNG, import |
| `ae_import_image` PNG/JPG/WAV (WAV gives a harmless "hidden property" warning) | SVG("invalid file type"); files in the agent application's temporary/virtual folder are often not visible to AE → copy the assets first to a regular folder (eg. `C:/aset-ae/`) |
| `ae_apply_gradient` Gradient Ramp 2 stops / 4-Color on static shape (sky) | Gradient on keyframe layer; gradient in batch |
| `set_expression` on Position/Scale/Rotation/Opacity/Anchor | Expressions on effect or path properties; `ae_reorder_layers` always "layer not found" → **stack order = build order**, build from back to front |
| `ae_export_contact_sheet` (5–8 times) and `ae_export_frame` → URL r2.dev | Viewing URL r2.dev from Indonesia (blocked) → relay: `media_import_url(url)` on MCP Higgsfield → `curl https://d2ol7oe51mr4n9.cloudfront.net/<user>/<media_id>.png` → Read. Relays sometimes fail ("Something went wrong"); re-export, the new URL usually passes |
| `ae_get_layer_info`, `ae_list_layers`, `ae_list_compositions` for number verification | Saving project, rendering, deleting comp. User must **Ctrl+S**; MP4 via Render Queue or `aerender.exe` |

The most common bridge traps:

1. **A new null is born at the midpoint of the comp** (`(960,540)` at 16:9, `(540,960)` at 9:16). `add_null_layer` is then immediately parented →
   all children who were not yet keyframed jumped −960,−540. Soon `modify_layer`
   anchorPoint `[0,0]` + position `[0,0]` on that null BEFORE any parenting.
2. **Parenting to a keyframed CAM** burns the CAM transform to child: position
   As it shifts, the scale also shrinks. After the parent, reset the position/scale of the child
   explicitly (or parent first, animate CAM later).
3. **Keyframes on parent layers use parent space.** Eyes in the head, no
   `[932,472]` (comp) but `[-28,-2]` (relative head center). Wrong space = section
   face thrown out of frame.
4. **Partial batch.** If one op fails with `stopOnError:false`, the other op remains
   implemented; read `results[i].ok` one by one, don't repeat the whole batch.
5. **Lottie: child positions are written in comp space**, not parent relative; converter too
   creates a duplicate comp if the name is the same and removes the gradient/image/mask/expression.
   `ip/op/st` in the precomp layer is translated correctly — use it for master timings.
6. **Contact sheet in the master zoomed precomp looks blurry** → the camera is not in
   master precomp layer, but null `CAM` inside each stage.

## Proven architecture

```
# <judul>                     comp master = rasio proyek (bawaan BITS 9:16 1080×1920) 30fps, durasi = VO
├─ VO (wav)                   detik 0
└─ > P01 … > P10              layer precomp, ip/op dari jeda VO, st = ip (lokal mulai 0)
     ### P01 <nama panggung>  precomp, durasi = segmen + 0,6 dtk (P04 +8 dtk bila dipakai ulang sebagai penutup)
     ├─ langit                rect seukuran comp dari Lottie → ae_apply_gradient
     ├─ CAM                   null, anchor [0,0] pos [0,0]; SEMUA layer dunia di-parent ke sini
     ├─ bukit, tanah, …       PNG 2× dari SVG, scale 50, anchor dari manifest, pos = pivot comp
     ├─ <tokoh> ROOT + 29 bagian   shape asli AE (lihat rig)
     └─ lapisan gelap/pagi/api  PNG/rect overlay, dibuat TERAKHIR (paling atas), opacity berkeyframe
```

**Camera = null CAM.** To see point (x,y) at zoom z:
`CAM.Position = [W/2 − x·z, H/2 − y·z]`, `CAM.Scale = [100z, 100z]` (W,H = master comp size). Keyframes with
`influence` 50–75 for ease. Zoom is never < 1.08 (Law 1 of stage cartoons).

**Comp reused as another stage** (cover uses campfire stage):
second precomp layer on master with `st` = ip − local_start_time; part animation
the ending is placed at that local time (example: 13 sec), separated from the first scene by
double keyframe hold (12.93 → 12.967) so there is no interpolation between scenes.

**96 px sliding accent** (one time, epoch change): keyframe Position precomp layer on
master on X axis — P08 `W/2 → W/2−96` (0.3 sec, influence 70→10), P09
increase Scale 100→111 and 111→100 at the same time so that the edges of the comp are not exposed.

## Workflow

0. Rundown per stage is locked to VO pause (`vo-pauses.html` or `ffmpeg silencedetect`),
   plus camera list per stage `(t, x, y, z)`. Stage cartoon style briefs remain mandatory.
1. **Skeleton through one little Lottie**: master comp + each precomp contains only layers
   `langit`, precomp layer mastered with `ip/op/st`. Import WAV VO to master.
2. **Illustrative assets from code** (`scripts/ae/bridge/aset-svg.py`): each asset = one
   drawing function (rect/ellipse/smooth path) in local coordinates with pivot
   determined; script writes SVG + `manifest.json` contains `png, post, anchor(px 2×),
   scale 50`. Render all with `node scripts/ae/bridge/svg2png.cjs <folder>`
   (puppeteer, a transparent PNG the size of a 2× SVG). `scripts/ae/bridge/package.json`
   lock puppeteer ^25 — run `npm install` in bridge folder before
   first time. Image according to camera zone: the one on
   beyond zoom ≥1.08 does not need to be drawn.
3. **Per stage, one `ae_batch`** sequence back → front:
   `add_null_layer CAM` → `modify_layer` CAM anchor/pos 0 → `import_image` + `modify_layer`
   (anchor, position, scale 50, initial opacity) per asset → `modify_layer parentLayerName:"CAM"`
   for all → `set_keyframes` cameras & assets → `set_expression` idle motion.
   `ae_apply_gradient` sky is called separately BEFORE the batch.
4. **Character**: `python scripts/ae/bridge/rig-tokoh.py "<comp>" <prefix> <x> <gy> <skala> [varian]`
   print ±90 op; add `modify_layer <prefix> ROOT parentLayerName CAM` and set
   reset ROOT position/scale (trap 2). Send as one `ae_batch` per character
   (±15 KB). After the rig is finished, the second batch contains poses/actions + idle expressions.
5. **Verify each stage** with `ae_export_contact_sheet` 5–8 key time → relay
   → see. Check: rig is intact (joints are not loose), background is not shifted (trap 1–2),
   overlay above, ≥10 moving objects. Finally contact sheet **master** at one time
   per stage + transition time.
6. **Submission**: ask user Ctrl+S (bridge can't save), delete test comp,
   render via Render Queue or
   `"C:/Program Files/Adobe/Adobe After Effects 2026/Support Files/aerender.exe" -project … -comp "# …" -output ….mp4`.
   State any remaining compromises (example: layer order that cannot be rearranged).

## Native character rig (`rig-tokoh.py`)

Proven pattern: **create shape in comp position → `modify_layer` anchor = joint point
(layer coordinates, relative shape center) + position = joint point (comp) → parent**.
Parenting "jump" keeps the view, and Rotation rotates right at the joint.

```
<p> ROOT (null, pelvis = gy − 214s, anchor [50,50])
├─ paha-L/R (anchor [0,−52s], sendi pinggul ±24s) → betis (lutut gy−112s) → kaki (mata kaki gy−16s)
└─ torso (anchor [0,76s], sendi pelvis)
   ├─ lengan-L/R (bahu ±52s, gy−340s) → lenganbawah (siku gy−262s) → tangan (pergelangan gy−190s)
   ├─ tunik-rumbai, leher
   └─ kepala (anchor [0,72s], leher gy−398s)
      └─ telinga, rambut-1..5, janggut (varian utama/anggota3), mata-L/R, alis-L/R, hidung, mulut
```

Manufacturing order = stacking order: rear leg (R) → rear arm (R) → torso →
head + face → forelimb (L). Scale 0.75 (distant), 0.85–0.9 (normal stage), 1.15–1.4
(close-up). Leather/tunic/hair variant on `VAR`; do not add variants to the name
real brands/figures.

Expression/action numbers used (all deterministic from `time`):

| Motion | Expressions / keyframes |
|---|---|
| Breath | torso Scale `[value[0], value[1]*(1+Math.sin(time*2.4)*0.015)]` (different phases per character) |
| Blink | eye Scale `var c=(time+0.4)%3.3; c<0.12?[value[0],value[1]*0.1]:value` |
| Road (gate) | thigh `value ± sin((time−t0)*11)*24`, calf `max(0, ±sin(…−1))*20`, opposite arm `*18`, ROOT y `−abs(sin)*6` — only in `t0<time<t1` |
| Jump | ROOT Position 3× (0.25 sec down-up 55 px), thigh `−abs(sin(π·2t))*25`, calf `+35` |
| Curved throw | arm Rotation 0 → −20 (raise) → 110 (release, influence 30) → 0; object: 3 keyframes Position (hand → top → receiver's hand) + Rotation 540–720 |
| Waving | arm Rotation −150 ↔ −120 every 0.3 sec |
| Hugging/anxious | R-arm −35, R-forearm −60, L-arm −70, L-forearm −40; eyebrows ±15; mouth Scale `[70,60]` |
| Surprised/happy | mouth Scale `[130,260]` in 0.03 sec; Eye Position shifts ±10 in head space |
| Sleep | ROOT Rotation −90 (cut, double hold), eyes Scale `[110,12]`, breath 1.6 Hz amplitude 0.03 |
| Fire | flame Scale `1+sin(time*13..21)*0.07..0.18`, Rotation `sin(time*8..10)*4..5`; firelight PNG opacity 30, Breathable scale 3 % |
| Flies/stars/bushes | Position `sin/cos` amplitude 30–80 px; star Opacity `value*(0.85+sin(time*2.3)*0.15)`; check Rotation `sin(time*1.7)*2` |

## What is compromised in this build (tell the user at the beginning)

- The order of layers follows the order of creation; objects that must pass in FRONT of the character
  must be created after the character, or recreated.
- Illustration assets in the form of PNG raster; change color/shape = edit SVG script, render
  repeat, change footage. Characters remain vector and fully editable in AE.
- No motion blur, no effects other than Gradient Ramp; blur/glow added by user in AE.
- Each character = ±15 KB of command text that must be written in full (bridge does not read
  opfile); 20 characters ≈ 300 KB. This is the biggest time contributor, not bridge latency
  (average `ae_batch` 6.5 sec, contact sheet 12 sec, relay 7 sec).

## Bridge checklist

- [ ] CAM: anchor `[0,0]`, position `[0,0]` before any children; the camera is only in CAM,
      silent master precomp layer (except sliding accent 96 px)
- [ ] All world layers are parented to CAM; after the parent, the position/scale of the asset is checked
      via `ae_get_layer_info` (ground must be `[0,0]`, scale `[50,50]`)
- [ ] Creation order: sky → background → ground → props → characters → objects
      thrown → light/night overlay
- [ ] Keyframe body parts in parent space; double hold (Δ1 frame) for inside cut
      reused stage
- [ ] Contact sheet for each stage visible to the eye (via relay if r2 is blocked), then
      master contact sheet one time per stage
- [ ] `apply_gradient` / `get_layer_info` / `export_*` are never inside `ae_batch`
- [ ] Closing message: Ctrl+S, delete test comp, `aerender` command, compromise list
