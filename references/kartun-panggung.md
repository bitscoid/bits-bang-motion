# Stage cartoon — flat educational cartoon explainer, one stage per scene

A stage-cartoon direction example (not a fixed menu). The reference numbers are from two types of videos: cartoon stories ±40 sec
with one character in five environments, and explainer ±80 sec (7 stages, 2 characters,
without caption). Common failures are noted below because the model is easy to believe
the result is correct.

**Definition.** Each scene is its own *stage* the size of the frame (1920×1080 +
overscan), vector drawn, full life (≥10 moving objects), has its own camera.
The camera only moves **inside** the stage (zoom 1.08–1.95, never wide).
Between stages: **cut**, or pan 96 px / 72 px with blur ≤10 px. VO brings
sentence; images carry meaning; **no caption**.

Distinguish from other modes in this skill:

| | Collage direction | Stage-cartoon direction |
|---|---|---|
| World | one large sheet of paper containing silent cutouts | many stages, each stage one frame |
| Main movement | camera pans over still assets | fill the stage in action; accompanying camera |
| Scene change | push-through camera | cut/shift 96 px |
| Background | cream paper + grain + stain | bright flat, no texture |
| Text | sentence + pill highlighter | zero caption; diegetic labels only |
| Assets | illustration generate → cutout | vector drawn + jointed raster head |

## Law 1 — One stage per scene, the camera is never wide

Reference project camera plan: 1.95 → 1.08 · 1.65 → 1.14 → 1.18 · 1.90 → 1.12 → 1.36 ·
1.45 → 1.57 → 1.17. **None under 1.08.** Characters in close-up
fills ~55–65% of the frame height, at wide it is still ~35%.

The real failure: the world is built as one giant (20,000 px) map that
explored the camera with a zoom of 0.2–0.7. Everything is moving, but half the video is finished
miniature — thumb-sized house, empty land 60 % of the screen. It still feels like it
"slide with a small image in the middle". The fix is not patchwork: the world
must be broken down into stages the size of the frame.

Camera pattern per stage: **hold 0.45–0.7 s → one move per beat VO → hold.**
Valid motion: push-in to object (1.12 → 1.45), tilt to roof / to ground
on a stage that is deliberately raised above the frame, following the subject
(jump: camera height following an arc, loose framing in the air). Zoom
logarithmically interpolated to make it feel even.

## Law 2 — Continuous within stages, cuts in between

VO sentence changes ≠ stage changes. As long as the space/cause-effect relationship
still help the audience, stay on the same stage and change the **act**:
the wall lifts to reveal the shelf, the meter needle rises, the green light turns on,
plants grow sequentially. Move stage only by location, scale, or method
explained that it had indeed changed. Reference project: 39.6 sec = 5 stages; 81 sec = 7.

Accented transitions only occur when there is a genuine change of place (2 of 6
changes in the reference project), the rest is cut directly. Proven figures:

```
keluar  0,28 dtk  offset = -d · q²        (q = 0→1)
cut
masuk   0,42 dtk  offset = +d · (1-q)³
d = 96 px horizontal atau 72 px vertikal, blur ≤ 10 px pada kontainer,
TANPA scale bump, TANPA garis-garis sapuan tambahan.
```

Offset is applied to the stage camera rig, not by shifting the frame
it's been cropped. Don't fly across the world 3 seconds (rise to the sky, dive into
underground, zoom out) — it's the "hold → pan away while zoom → cut → repeat" pattern
which is tiring.

Cutting between stages is **not** a violation of "Structural prohibition #1" on SKILL.md
as long as each stage is live (its content is in action). What is prohibited are still images
which is faded.

## Law 3 — Each stage has ≥10 moving objects

Not decoration: each object describes a place, activity, or relationship. Example
which is evident: fan spinning (`t·100°`), meter needle swaying, status light
pulsating, water drops propagate **following the pipe path** (parametric
`getPointAtLength`, not dash-offset), river ripples shift, smoke/steam rises
with keyframed opacity, dust blowing, birds passing by, clothesline swaying,
tree leaves breathing, chickens walking with moving legs, shelf lights on
sequential then random-deterministic flashing, plants growing then wilting, cracks
spreads (stroke-dashoffset), layers of soil accumulate, the water level drops.

Particles: **one motion tween + one keyframed opacity tween**
(`keyframes:{opacity:[0,.9,.9,0]}`), both `repeat:-1`. Two tween opacity
infinity of the same element overlapping each other — the vapor never appears.

## Law 4 — Rig the joint, not the whole picture

A complete image has no joints. Proven hierarchy (local coordinates, leg at y=0):

```
root (pelvis di 0,-214)
├─ thigh_L/R  translate(±26,-214)   paha 118 → lutut di +102
│  └─ shin     translate(0,102)     betis 108 → mata kaki di +96
│     └─ foot  translate(0,96)
└─ torso       translate(0,-214)    badan -152..+8, leher -178..-138
   ├─ arm_R    translate(50,-126)   lengan atas 98 → siku +78    (digambar SEBELUM badan)
   │  └─ fore  translate(0,78)      lengan bawah 90 → pergelangan +74
   │     └─ hand translate(0,74)
   ├─ arm_L    (sama, -50; digambar SESUDAH badan)
   └─ head     translate(0,-160)    dagu di sendi leher, overlap 14 px ke leher
```

Idle that allows the character to live without "doing" anything:
body `±1,1° / 1,7 dtk`, head `±1,7° / 2,3 dtk`, arm `±1–1,5° / 1,9 dtk`,
**blinks every ≈3.5 sec for 0.13 sec** (offset per character so they are not simultaneous).
Path: `step = sin(t·8)`; `step·15°` thighs, `max(0,step)·18°` calves, body
up and down `|step|·3–4 px`, **the elliptical shadow at the feet also shifts**. Jump: thighs,
shank, arm, shadow (shrinks in the air) all function one curve `jump(t)`.
Small action in each sentence: pointing (upper arm 6° → -72° in 0.7 sec),
waving, drawing (arm -62°/-10° yoyo 0.42 sec + crank `+=180°`), fanning
face (forearm -40° ↔ -70°, 0.35 sec).

Expression = swap head image (happy/anxious/surprised), not morph. Blink =
draw the second head with eyes closed, opacity 0 → 1 → 0.

Foot shadow: ellipse `rx ≈ 72·skala, ry 16, opacity .13`, drawn **before**
The characters move along as they walk.

## Law 5 — Transforms are written manually; GSAP should not touch joints

The two most common pitfalls:

1. **`transformOrigin` GSAP in SVG is relative to the bounding box**, and the group bbox
   changes as the child moves. As a result the shoulders, neck, fan shaft, chicken legs
   — everything spins at a shifting point: the head looks loose, the propeller
   floating off its axis, legs trailing behind the body.
2. **Tween `x`/`y` GSAP on a group that already has `translate(...)` override
   translate it** (absolute value, not addition). Power poles disappear, clouds
   never moved.

Solution (null-per-joint pattern): each joint has a proxy `{tx,ty,x,y,r,sx,sy}` and
attribute `transform` written alone —

```js
function J(el,tx=0,ty=0){const j={el,tx,ty,x:0,y:0,r:0,sx:1,sy:1,
  apply(){el.setAttribute('transform',
    `translate(${j.tx+j.x},${j.ty+j.y}) rotate(${j.r}) scale(${j.sx},${j.sy})`);}};
  j.apply();return j;}
tl.to(j,{r:-62,duration:.42,onUpdate:j.apply},at);     // sumbu putar = titik asal lokal
```

Derived rules: group **placement** (`translate`) and group **which
animated** always two different elements. GSAP can be directly touched
`opacity`, `attr`, and `x/y` on elements **without** transform (rect/circle
with `x/cx`), or `scaleX/scaleY` on a single element (the bbox is fixed).

## Law 6 — Zero captions, text is only diegetic

The reference project doesn't have a single sentence on screen. Existing text is part
world: "AIRLOCK" board, "O2" tube, "DATA CENTER" plate, "FOR SALE" board. Sentence
The VO is not rewritten on screen — if the audience needs to read, the image does
not explained yet. The sentence highlight + pill highlighter belongs to collage mode, doesn't it
this mode.

## Law 7 — Flat bright palette; not paper, not grain

Creamy paper + grain + water stain is skin *cartoon collage* — in this mode
looks vintage and wrong. What's evident: pale gradient skies
(`#BFDDE3 → #F6EFDD` or `#EDB095 → #F8D8AD`), land `#D88560`/`#E6D5AC`, beige
`#FFF3DC`, navy `#345867`, teal `#237C80`, mint `#8DD3C3`, gold `#F4BC52`, coral
`#E0714F`. Flat fill, no outline, no texture, no vignette. Shadow only
contact ellipses on the ground and dark sides of buildings 0.86–0.9× base color. Select a palette
of the theme remains in effect (Law #3 SKILL.md) — which is locked here only
**no texture**.

## Character: raster head + vector body

Proven pipeline (identity may be from user photo, may be anonymous):

1. **Generate HEAD only** (one image, transparent background). Prompt that
   worked (without mentioning any brands):
   > ONE isolated front-facing cartoon HEAD, centered, generous margin. No body,
   > no neck below the jaw, no shoulders, no text. VERY MINIMAL flat 2D
   > educational-cartoon style: broad softly rounded head, simple small ears,
   > hair as ONE solid silhouette (no strands, no highlights), eyes ONLY TWO
   > SMALL SOLID BLACK DOTS (no sclera, iris, highlights, eyelids), two tiny
   > eyebrow strokes, nose omitted, mouth a tiny curved smile line. Flat fills,
   > ~3 colors, no gradients, no outlines, no shading. A clean silhouette for a
   > cutout animation puppet.
   Add identity characteristics (skin color, hair style, glasses, plain hijab
   one color) as a separate sentence.
2. **Expressions & blinks are made local** — `scripts/kepala-ekspresi.py`: detect two
   pupil (dark, almost square component in the center of the face) and mouth (component
   wide-thin below), then redraw: blink = skin ellipse + line
   curved; anxious = sunken mouth; shocked = circle. Produce
   `<nama>-{senang,cemas,kaget}[-kedip].png` + `kepala-meta.json` (bbox, pupil,
   skin color). There is no re-generation for expressions.
3. **Vector drawn body** with Law 4 hierarchy; the head is attached to the joint
   neck with `<image>` whose chin (bottom of bbox) is right at (0,0) and overlaps
   14 px to neck. Head width ≈ 150 px on a 130 px wide body.
4. All variations of costumes (shirts, pants, dresses) via body color & path; head
   the same one is reused. Approved masters are frozen.

No generate access: a simple vector head built in code works
(skin circle, hair silhouette, two eye points, mouth line) — enough for
this style.

## Proven stage for "process & impact" stories

Home page (figure + mobile, response balloon, flying signal) · machine exterior
large (push-in → wall raised → fill on → tilt to roof) · edge mill
river (two flow direction + circle arrow) · tower & sky (high stage:
tilt follows vapor to clouds, rain, wind) · well & cross-section of land (surface
at y≈520, layer buildup, aquifer, suction pipe labeled) · dry soil &
dry season (sun rises, cracks, plants wilt, figures fan) · map of rice fields
(grid fills with water sequentially, rain bands shift) · return to stage
before with the camera closer as cover.

Character height scale ≈ 520 px at scale 1 (head 186 + body). Stage
with underground: character height 0.85 and layer ≤ 440 px so that the head and
The aquifer fits one frame at zoom 1.08.

## Verify

Snapshot 20–24 seconds of key (`scripts/snap.mjs`) → 4 column contact sheet, then
judge by eye: **is there a wide frame?** head/turret cut off? character
"loose" at the joint? objects that should appear are not there (tween sign overrides
translate)? For continuous sequences, render a full stage 8 fps GIF —
not a montage — to prove there is no fracture. Additionally mechanical check:
`grep` no `transformOrigin:'0px 0px'` / `rotation:` on the joint, and no
there is `tl.to(<grup ber-translate>,{x|y})`.
