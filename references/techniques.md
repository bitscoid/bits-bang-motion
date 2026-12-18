# Techniques — proven recipes for effects

All prescriptions were declared generic; numbers are a proven starting point,
not law. Fonts, colors and content always belong to the brand user.

## List of contents

1. Live typography (split per letter, emphasis & highlight optional, alternating direction) + 1b. Background contrast
2. Directional motion blur (main differentiator from "web animation")
3. Camera: push-through (optional, motivated)
3b. Shot size: camera to element (wide ↔ medium close-up ↔ close-up)
4. Camera: 3D pan along sentence by word
4b. Transitions between scenes — correct hierarchy
5. Light leak transition
6. Glow properly (and when not to)
7. Three.js background: nebula, dust, grid, 3D ornament, bloom
7b–7d. Bright & changing backgrounds, moving backgrounds, background surfaces (including grainy gradients)
7e. Object rendering style menu (flat, clay, glossy, glass, isometric, gold, neon line)
8. Icon tiles & UI mockups
9. Deterministic typing / live numbers
9b. Video as footage layer (clip, timeline sync, export)
10. Pitfalls (bugs that have occurred)

---

## 1. Living typography — recipes that work vs. those that fail

Two patterns often emerge. Film A feels stiff: every
the title is ALL CAPITAL, one wide font weight 800, always in the middle, in
with the same letter stagger, without any emphasis, without size variations.
Film B feels alive: sentence case weight 500, ONE keyword
per sentence in a pill that expands from the left + sparkle, punctuation
appears separately afterwards, the size and direction of entry alternate each scene,
some sentences are placed near the object (not always in the middle), and
Dark scenes alternate with light scenes. Recipe B:

> **Shape warning.** In film B, the highlight is a blue pill
> expands from the left with a small star (sparkle) in the corner. That
> SIGNATURE the project, not the rules. The only rule is: sentences
> has emphasis. Word highlighting is ONE way and OPTIONAL — multiple films
> good ones with no highlights at all (word for word dim → full, size,
> pause, icon/UI next to word). When used, SHAPE is selected in the style brief
> and consistent in one video, not mandatory in every sentence; ORNAMENTS
> (star, dot, flash) are optional and are derived from the brand shape.
> Two different projects with the same pill + star = copy skin.

**Press menu** (select one per video; `tanpa` is a valid choice):

| Variant | Taste | Suitable for |
|---|---|---|
| `tanpa` — no fields/lines; word by word dim → full, size, pause, or icon/UI next to word | calm down, the product speaks | SaaS, AI, minimal branding, feature announcements |
| `pill` — color block expands from the left | firm, digital products | apps, SaaS, tech |
| `under` — thick underline drawing from the left | editorial, calm | finance, productivity, journalism |
| `marker` — slanted highlighter strokes, slightly transparent | warm, humane | education, community, culinary |
| `box` — thin line box draws perimeter | technical, precision | developer tools, hardware |
| `color` — only word color changes, no fields | luxury, minimal | fashion, property, automotive |
| `strike` — strikethrough line then replacement word appears | ironic, before/after | promo "not X, but Y" |

**CSS**
```css
.line{font-size:112px;font-weight:500;letter-spacing:-.015em;color:#fff;white-space:nowrap;
  text-shadow:0 4px 28px rgba(0,0,0,.5);line-height:1.1;opacity:0}
.line.sm{font-size:74px}.line.md{font-size:92px}.line.lg{font-size:128px}
.line.xl{font-size:150px;font-weight:600;letter-spacing:-.02em}
.line.ink{color:var(--ink-dark);text-shadow:none}          /* versi untuk adegan terang */
.wd{display:inline-block;white-space:nowrap}
.ch{display:inline-block;will-change:transform,opacity,filter;opacity:0}
.txt2{display:inline-block;opacity:0}                        /* tanda baca OPSIONAL: hanya bila kalimat memang bertanda baca */
/* kata sorotan: .hl + satu varian bentuk; <i> adalah bidang/garis yang digambar */
.hl{position:relative;display:inline-block}
.hl i{position:absolute;transform:scaleX(0);transform-origin:0 50%}
.hl-t{position:relative;opacity:0}
.hl.pill{padding:.02em .24em .04em;border-radius:.26em}
.hl.pill i{inset:0;border-radius:inherit;background:linear-gradient(95deg,color-mix(in srgb,var(--accent) 70%,#000),var(--accent) 60%,var(--accent-lit))}
.hl.pill .hl-t{color:#fff}
.hl.under i{left:0;right:0;bottom:-.04em;height:.14em;border-radius:.07em;background:var(--accent)}
.hl.marker i{left:-.1em;right:-.1em;top:.5em;bottom:-.02em;background:var(--accent);opacity:.55;transform:scaleX(0) rotate(-1.5deg)}
.hl.box i{inset:-.06em -.14em;border:.04em solid var(--accent);border-radius:.12em;background:none}
.hl.color .hl-t{color:var(--accent)}      /* tanpa <i> */
/* ornamen OPSIONAL — hanya bila bentuk brand memintanya; ganti path dengan bentuk brand */
.hl-orn{position:absolute;width:.46em;height:.46em;right:-.22em;top:-.24em;fill:var(--accent-lit);opacity:0}
```

**Markup** — only `.txt` is split per letter; highlighting and punctuation
have their own tween (example variant `under`, without ornaments):
```html
<h1 class="line md"><span class="txt">Capek ngetik</span>&nbsp;<span class="hl under" id="hl-a"><i></i><span class="hl-t">caption</span></span>&nbsp;<span class="txt">satu-satu</span><span class="txt2">?</span></h1>
```

**JS** — four entrances/exits + pill + punctuation:
```js
const inUp  =(ch,el,at,{dur=.8,st=.024}={})=>{tl.fromTo(ch,{opacity:0,yPercent:60,scaleY:1.45},{opacity:1,yPercent:0,scaleY:1,duration:dur,ease:'power4.out',stagger:st,immediateRender:false},at);blurTween(tl,el,at,30,0,dur,VERT);};
const inLeft=(ch,el,at,{dur=.75,st=.02}={})=>{tl.fromTo(ch,{opacity:0,xPercent:-45},{opacity:1,xPercent:0,duration:dur,ease:'power4.out',stagger:st,immediateRender:false},at);blurTween(tl,el,at,50,0,dur,{ease:'power4.out'});};
const outUp =(ch,el,at,{dur=.4,st=.01}={})=>{tl.to(ch,{opacity:0,yPercent:-70,duration:dur,ease:'power2.in',stagger:st},at);blurTween(tl,el,at,0,45,dur+.1,{ease:'power2.in',...VERT});};
const outLeft=(ch,el,at,{dur=.4,st=.01}={})=>{tl.to(ch,{opacity:0,xPercent:-60,duration:dur,ease:'power2.in',stagger:st},at);blurTween(tl,el,at,0,55,dur+.1,{ease:'power2.in'});};
/* mark(): menggambar bidang/garis sorotan apa pun varian bentuknya, lalu memunculkan katanya; ornamen hanya bila ada */
const mark=(hl,at)=>{const i=$('i',hl);if(i)tl.fromTo(i,{scaleX:0},{scaleX:1,duration:.5,ease:'power3.out',immediateRender:false},at);
  tl.fromTo($('.hl-t',hl),{opacity:0,yPercent:60},{opacity:1,yPercent:0,duration:.7,ease:'power4.out',immediateRender:false},at);
  const orn=$('.hl-orn',hl);if(orn)tl.fromTo(orn,{opacity:0,scale:.2,rotate:-40},{opacity:1,scale:1,rotate:0,duration:.5,ease:'back.out(2)',immediateRender:false},at+.22);};
const popDot=(el,at)=>tl.fromTo(el,{opacity:0,yPercent:60},{opacity:1,yPercent:0,duration:.5,ease:'power4.out',immediateRender:false},at);
```
One-sentence sequence with highlights: `inUp(ch)` → 0.4–0.6 s later `mark(hl)` →
`popDot(txt2)` 0.25 sec later — ONLY if the sentence is punctuated. Without
highlight: text-only door (e.g. per word or dim → full); delete span `.hl`, and delete it
`.txt2` if the sentence is unpunctuated (default for titles and claims).

**Hard rules of typography (from failure A):**
1. Sentence case, weight 500–600. ALL CAPITAL + 800 weight + wide font
   only for ONE emphasis scene, not all.
2. Highlight the word OPTIONAL — decided in the style brief, not default. When
   used: form from menu above, one form per video, not required
   each sentence, different from the previous project; ornaments are not default.
   If not: stress from word order, size/weight, dim → full, pause,
   or objects next to words. What is rejected remains a flat sentence without
   any emphasis.
3. Two consecutive scenes cannot be the same in: size (sm/md/lg/xl),
   incoming direction (inUp/inLeft), position (center / near object / top-left).
4. Long sentences are split into two lines with different weights (500 then 600),
   or the second line becomes `.txt2` which pops next.
5. DEFAULT WITHOUT POINTS titles, claims and short phrases (especially ≤ 4 words or one
   row). Punctuation only when it changes meaning or rhythm: `?` for questions
   for real, point for the deliberate style of two short sentences in a row, `!`
   very rare. The style is decided once in the style brief and is consistent. When used,
   punctuation is a separate element that appears last (`.txt2` + `popDot`) — but
   don't add a dot just because the recipe has `popDot`.
6. The text attached to the object (mockup, card) is positioned on its side
   (`.pos` + left/top), instead of being forced to center above the object.

## 1b. Contrast: the background is subordinate to the text

Failure example: 96 white light bars with more additive bloom
brighter than the title → the white letters lose their edges and background noticeably
busy without contrast. Measurable rules:
- **Text pocket**: in the text area, background luminance ≤ 25 % (dark) for
  white text, or ≥ 80 % (bright) for ink text. When the background is busy,
  put `.pocket` (radial-gradient dark 55 % → transparent) below
  text and turn it on along with the text.
- **Any background elements (particles, shapes, textures, lines)**: colors taken from the DARK side of the palette (not
  white), opacity ≤ .35 inside the text pocket, the number of bright elements that
  looks ≤ 40, small size. Bloom threshold is high (≥ .55) and only
  for objects — not background layers.
- **Quick test**: shoot frame when title is full, convert to grayscale; if
  there are parts of the background as bright as the letters, the background is too busy. If it's all text
  hidden background should feel CALM, not "interesting".
- **Dark–light rhythm**: alternating dark and light scenes (e.g. cards
  bright “paper” with ink text) — contrast between scenes is stronger
  rather than any effects within the scene.

## 2. Directional motion blur — `feGaussianBlur` SVG

`filter: blur()` CSS blurred in all directions → looks "out of focus".
Motion blur AE blurs in the DIRECTION of motion. `feGaussianBlur` accepts
`stdDeviation="x y"` separate:

```js
// buat <filter> sekali per tween, lebarkan kotaknya (default memotong ekor)
f.setAttribute('x','-70%'); f.setAttribute('y','-70%');
f.setAttribute('width','240%'); f.setAttribute('height','240%');
// tween nilai 30→0 saat masuk, 0→50 saat keluar; sumbu ikut arah gerak
blur.setAttribute('stdDeviation', `${v} ${v*0.08}`);   // gerak horizontal
```

Install filter when tween starts, REMOVE when finished (`filter:'none'`) —
elements that continue to use SVG filters are re-rasterized every frame, expensively.

## 3. Camera: push-through (optional, motivated)

One of the transitions from menu §4c — ±1 allowance per video, only if there is a reason
(§4b), not transitions between all segments. Three steps on the `#world` rig (whole world):

```js
const camThrough = (atCut, {push=2.0, from=1.5, inDur=.5, outDur=.95,
                            oOut='50% 50%', oIn='50% 50%'} = {}) => {
  tl.set(rig, {transformOrigin:oOut}, atCut-inDur);
  tl.to (rig, {scale:push, duration:inDur, ease:'power2.in'}, atCut-inDur);
  tl.set(rig, {transformOrigin:oIn, scale:from}, atCut);
  tl.to (rig, {scale:1, duration:outDur, ease:'power3.out'}, atCut);
};
```

- Push ENTER to the text that goes (`power2.in` = getting faster), cut,
  drag BACK from the new text that is born oversized (`power3.out`).
- The scale jump at the cut point is NOT visible because it occurs during the frame
  empty / covered in light leaks — on purpose, this is the film technique.
- `transformOrigin` designates TEXT POSITION (middle for hero; ~'50% 22%'
  for scenes with text above) — zoom should be towards the subject.
- Sync with WebGL camera (`camZ`) adds depth, but DOM rig
  which brings a "camera" feeling.

## 3b. Shot size — camera to element (so it's not static)

"Zoom in-out" in motion graphics means **change of shot size**: the camera moves closer
one element that is telling the story, then back again. Camera breath a few percent (§4b)
it's almost invisible — it's a base layer, not the answer when a video feels static.

**Shot vocabulary** (scale is calculated from the size of the element, not a fixed number)
- **Wide** — the entire composition is visible; used when many elements or wide text is necessary
  read together.
- **Medium close-up** — main elements with a little context; target fills approx
  one third to one half of the frame.
- **Close-up** — one element or detail fills most of the frame; used for
  emphasis, action moments, or small details that must be read.

**Choose a target and time**
- Focal point = the center of the element that *is* telling the story: text that has just appeared, objects that are
  arrives, a button is clicked, a detail is called a sentence. The camera welcomes, not chases.
- Shot changes following the fill beat. Common pattern: close to element A → back to wide
  when the composition requires the entire frame → close to element B. Vary the size; two shots
  with the same size in a row feels flat.
- Two movement tempos: **shift shot** (short, ease in-out) and **slow push moment
  hold** (slow, ease sine) so that hold doesn't die.
- At the cut point, the camera can be directly in close-up without tween — the scene is close,
  then back off. Videos can also be opened in close-up.
- Covers that are held (logo, CTA) are still given a gentle push; don't freeze.
- Avoid going back and forth closely–much faster than the reader has time to read or
  look — feel dizzy. The text appears after the camera arrives, not in the middle of the move.

**Rig**
```js
const CAM = {s:1, fx:W/2, fy:H/2};                       // skala + titik fokus (koordinat dunia)
const shot  = (at, dur, s, fx, fy, ease='power2.inOut') => tl.to(CAM, {s, fx, fy, duration:dur, ease}, at);
const cutTo = (at, s, fx, fy) => tl.set(CAM, {s, fx, fy}, at);   // lompat di titik cut
// ukuran dari elemen: fill ≈ bagian frame yang diisi target (close-up besar, medium close-up sedang)
const rectIn = (el, root) => { let x = 0, y = 0, n = el;
  while (n && n !== root) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; }
  return {x, y, w: el.offsetWidth, h: el.offsetHeight}; };          // elemen SVG: pakai getBBox()
const frameOn = (el, fill) => { const r = rectIn(el, world);
  return [Math.max(1, Math.min(W * fill / r.w, H * fill / r.h)), r.x + r.w / 2, r.y + r.h / 2]; };
// di render(t):
function applyCam(t){
  const s = CAM.s * (1 + .01 * Math.sin(t * .7));                  // napas halus di atas shot (opsional)
  let tx = W/2 - CAM.fx * s, ty = H/2 - CAM.fy * s;
  tx = Math.min(0, Math.max(W - W * s, tx)); ty = Math.min(0, Math.max(H - H * s, ty));   // tepi dunia tak tersingkap
  world.style.transform = `translate(${tx}px,${ty}px) scale(${s})`; }
// contoh: shot(T, .8, ...frameOn($('#judul'), .6)); shot(T + 2, .7, 1, W/2, H/2);
```
- One scale system per wrapper: if the scene uses `shot()`, do not tween at the same time
  `scale` on `#world` from `breathe()`/push-through; stack your breath inside `applyCam`.
  Use equivalent helpers in the project: `look()` = shot to the point, `home()` = wide.
- The world/setting must be wider than the frame (overscan) so that the edge clamp does not lock the shot.

**Layer**
- Elements that are part of the world also zoom. Labels, captions, and screen interfaces
  placed on the screen layer (HUD) outside the rig, so that it doesn't expand or cut off the edges.
- Local cameras can be installed per round (eg. closer to the click or reveal area
  pulled back from large scale) without disturbing the world camera. Vibration impact on
  separate packaging.

**Check**
- Portrait at the top of each shot: text is not cut off at the edges, edges of the world are not exposed.
- Raster assets are sharp enough for close-up scale (resolution ≥ scale × display size).

## 4. Pan 3D across sentences

For 1 (max 2) special segments: one sentence WIDER than the frame,
the camera pans across it, each word rising as it passes.

```js
// x menaruh pivot di tengah frame; xPercent (relatif lebar kalimat)
// membawa kamera — bebas dari lebar font aktual
tl.set(line, {x:W/2, xPercent:-6, rotateY:10});          // parent: perspective
tl.to (line, {xPercent:-94, duration:2.9, ease:'power1.inOut'});
tl.to (line, {rotateY:-10,  duration:2.9, ease:'power1.inOut'});
// kata: dim → terang saat kamera lewat
tl.fromTo(words, {opacity:.2, yPercent:16, scale:.96},
  {opacity:1, yPercent:0, scale:1, duration:.55, ease:'power2.out',
   stagger: panDur/(nKata-1) * 0.95});
```

The key feels: the word in FRONT of the camera is dim (~20%) waiting, the word is already
bypassed remains bright; The `rotateY` swings (not static) to give it a dolly feel
curved; WebGL camera also shifts `camX` in the same direction for background parallax.

## 4b. Transitions between scenes — correct hierarchy

Two types of transitions that feel cheap: translational whip (opening the gap
black, reads "page move"), and spin/yaw/roll shock (sudden zoom +
blur is a video editor preset language, not motion design). Correct order:

1. **Breathing camera** (foundation, always on): slow zoom drift world rig
   `sine.inOut` ±4-5% per scene, alternating directions, chained without jumps.
   The camera never stays still and never jerks. This breath is just a layer
   basic — does not read as "zoom in-out"; for this reason, use the shot size (§3b).
2. **Choreography of intersecting elements**: old scene elements come out (fast,
   `power2.in`, directional blur) WHILE new scene elements enter — slices
   it's the timing that makes the movement feel alive, not the camera effects.
3. **Object wipe**: ornament (star/brand shape) wipes NEAR the lens and
   closing the frame exactly at the cut point; the scene changes behind it. Recipe:
   position z ≈ (camZ - 3), world scale ~2× frame-height-at-that-distance,
   `power1.inOut` diagonal trajectory ~1 second, scale peak right at cut,
   Alternating directions between uses. Watch out for old tween still writing
   same ornament property — it kills wipe (time overlap check).
4. **Motivated zoom**: push-through as TRANSITION (±1 allowance per video) ONLY
   when there's a reason — dive into the mockup screen, dive into the logo hole. Zoom without
   motivation feels the shock effect. This section is specifically for transition zoom: the camera approaching
   to the currently clicked area of the UI and then back out again is the demo language, not the effect
   shock, and does not count towards the quota (§8 "Camera follows UI interaction").

Element-driven exit remains a good recipe: old elements fly PAST the lens
(scale ~2.2 + blur + stagger), the camera only follows smoothly (no jumps).

### 4c. Transition menus — not sweeping square blocks

Common failure: "object wipe" is a giant flat block of color that
passing at an angle feels awkward and cheap, and easily repeatable if the example calls for it
wipe the object first. Successful films use depth: 3D push-through, glass cards that spin in, tiles
the `rotateY` of depth, the element that passes through the lens with thickness.
Select from this menu; in one video there are at least TWO types, at least ONE
depth (3D/perspective), and wipe at most twice:

| # | Transition | How to | Taste |
|---|---|---|---|
| 1 | 3D Push-through | `camThrough` + layer with different `translateZ` (perspective 1400px) so the front layer passes faster | dive into the world |
| 2 | Card/object rotates in (`rotateY` −35° → 0, `perspective`) | the next object comes from the depths while rotating, the old one goes the other way | premium, tactile |
| 3 | Objects pass through the lens with THICKNESS | extruded logo/glass card/3D tile (not a flat square) enlarges 1 → 2.5×, directional blur, momentary closed frame | cinematic |
| 4 | Sweep of light (light leak / bloom through) | light covers 40–60 % of the frame at the cut point, not 100 % | soft |
| 5 | Mask reveal through brand form | the new scene is visible through a hole in the shape of an enlarged logo/letter (`clip-path`/`mask`) | strong brand |
| 6 | Whip with directional blur | world shifts 120–200 px + blur 18 px, 0.3 sec, in changing directions | energetic |
| 7 | Rack focus / depth | old scene blurred & zoomed out at the back, new scene sharp from the front | narrative |
| 8 | Intersecting choreography without cuts | old elements are coming out quickly while new elements are coming in; camera keeps breathing | flowing |
| 9 | Change the background behind #1–#5 | dark↔light/color block alternation occurs when the frame is closed | new segment |

Rejected as default: full-swept flat square/block of color
frames, thin sweeping lines, and one type of transition that is repeated throughout
cut. Wipe is allowed only if the object is meaningful and has depth (card
glass, extruded logos, tiles), not a flat surface.

Transitions without cuts brought by objects (new scene objects become wipe, exit from
screen, match cut shape + change render style, pull back to reveal destination, hand
pick-up, penetrating symbols, pushing parade, thin turn → color card opening,
the page rises in piles, the growing point, the container blooms/shrinks, the results move away so
sentence, zoom to UI snippet, fade then toggle, delete-type) is in the topic-based direction → "Transition menu that
carried objects." A palette of color fields that BECOME the backdrop for the next act — the logo stays on
place and turn color on the field lines — not passing decorative blocks: allowed,
at most twice per video.

## 5. Light leak transition

Not sweeping lines of light (cheap looking), but balls of soft light
seeping from the edge, alternating left/right:

- rounded div ±2400px, light core radial-gradient → transparent, `blur(64px)`,
  `mix-blend-mode:screen`, **on the TOPEST layer** (above the vignette;
  it is light in front of the lens, not a property of the world)
- enter `sine.in` 40% duration → exit `sine.out` 60%; slow diagonal drift
- color according to brand accent

## 6. Correct glow

Expensive lesson: **glow in all titles = dull, tacky text**.

- Title: full white + `text-shadow: 0 4px 28px rgba(0,0,0,.5)` only
  (legibility drop shadow, not glow).
- Glow is saved for product OBJECTS: tiles/cards (bright rim border + inner glow
  rising from the bottom), mockups, ornaments, spectrum bars — objects that do exist in the concept.
- Realistic elements (app store row, buttons) NO glow at all —
  the more realistic the element, the more false the glow.
- Bloom WebGL: `threshold ≥ 0.5`. Low threshold makes the background bloom
  and the entire frame is white (has happened before).

## 7. Three.js Background

Layers from back to front, all tied `state`:

- **Nebula**: plane fbm-noise shader, `NormalBlending` (DO NOT additive —
  stacking via bloom → white), vertical gradation: `exp(-((y-0.02)*3.4)^2)`
  lit horizon, top dimmed ~70%. It's the antidote to "flat backgrounds".
- **Dust**: 1000–1500 `Points`, size ∝ 1/z, flicker via sine per-seed.
- **Floor grid**: `fwidth`-antialiased shader, fade MUCH before horizon
  (lines that meet at the horizon stack up into a bright band cutting through the text);
  opacity per scene 0.2–0.6, no more.
- **3D ornament** (star ✦, brand shape): `Shape` + concave curve →
  `ExtrudeGeometry` + bevel, `MeshStandardMaterial` + DirectionalLight —
  Basic material looks flat, and flat = PPT. Shake the Y axis with
  sine ±0.55 rad, DO NOT rotate fully (flat object seen from the side =
  a line). One "hero" ornament flashes quickly during the transition.
- **Tunnel/rush**: SHORT particles (len 0.8–2.5), medium-dark color,
  ≤300 pieces, opacity ≤0.6 — white long line version is too busy
  and make the text not contrast.
- **Bloom**: `UnrealBloomPass(strength .75–.95, radius .7, threshold .52)`,
  + small pulse following the beat.
- **WebGL Camera**: dolly `camZ` per scene + handheld slow sine sway +
  shake beat via high frequency sine.

Cheap additional gradient: div `mix-blend-mode:screen` contains
radial-gradient accent below-center, INSIDE the `#world` rig.

## 7b. Bright background & background changes between scenes

The dark WebGL background in §7 is only one language. One of the films accepted
change the background according to the segment: dark base for the problem → light
for solution → dark back for emphasis → color block for CTA. That
EXAMPLE, not a template: bright can be soft gradient two color palette, color
flat pastels with blobs, solid color blocks, textured paper, or photos
with gradation. Light version of the recipe (paper and gradient using CSS
same, just replace `background`):

```css
.paper{position:absolute;inset:0;opacity:0;visibility:hidden;
  background:linear-gradient(180deg,#F7FAFF 0%,#EEF4FF 55%,#E6EEFF 100%)}
.paper .b{position:absolute;border-radius:50%;pointer-events:none}          /* blob warna lembut, ikut palet */
.paper .b1{left:-260px;top:-380px;width:1100px;height:1100px;background:radial-gradient(circle,color-mix(in srgb,var(--accent-lit) 38%,#fff) 0%,transparent 68%)}
.paper .b2{left:1180px;top:520px;width:1000px;height:1000px;background:radial-gradient(circle,color-mix(in srgb,var(--accent) 22%,#fff) 0%,transparent 66%)}
.line.ink{color:#0B1B33;text-shadow:none}                                    /* teks untuk latar terang */
```
```js
/* ganti latar DI BALIK cut/wipe: frame sedang tertutup, lompatan tak terlihat */
tl.set('#paper',{autoAlpha:1},atCut); tl.to('#gl',{opacity:0,duration:.25},atCut);
tl.to('.vignette',{opacity:.35,duration:.4},atCut); tl.to('.bgfx',{opacity:0,duration:.25},atCut);
tl.to('.paper .b',{x:60,y:-40,duration:3,ease:'sine.inOut',yoyo:true,repeat:1,stagger:.4},atCut); // blob hidup
/* di t=0 (loop): kembalikan semuanya */
tl.set('#paper',{autoAlpha:0},0); tl.set(['#gl','.vignette','.bgfx'],{opacity:1},0);
```
When to change: whenever needed, planned in the style brief — mood
or the segment topic changes (problem → solution, claim → product, content → CTA),
colorful brands demand color rhythm (alternating fields of palette colors), or
on-screen actions change it (toggle turned on, object covering lens, icon
enlarges to fill the frame). One mood short segment is allowed
background color, but the background remains MOVING (§7c) — still background is rejected.
What is not valid: backgrounds that are never considered (auto dark
because the previous film was dark) and the changeover is without a trigger. When changing: on
cut/knock point, behind wipe/object (camThrough/wipe/leak), or as
consequences of on-screen action — never cross-fade without cause; replace text
variant (`.ink`) and dark pocket (`.pocket`) are turned off in bright scenes;
vignette lightened (0.3–0.4), WebGL bloom turned off. Bright gradient
example: `background:linear-gradient(160deg,color-mix(in srgb,var(--accent-lit) 30%,#fff),#fff 55%,color-mix(in srgb,var(--accent) 14%,#fff))`.

##7c. Background motion menu — "motion every second" does not mean objects passing by

Common failures: films for different topics wear equally
rods/pieces of light that shoot to the side, because of the rule "must move
exist in the world (objects passing by) every second" read narrowly — the model chooses a method
cheapest then look for the reason from the product. The background motion is selected in the style brief from
this menu, and should be different from previous projects:

| # | Background motion language | Taste | Notes |
|---|---|---|---|
| 1 | Textured background + breathing camera + one smooth motion (tint/light/grain shifts slowly) | quiet, expensive | the quietest option that is still valid; completely still background rejected |
| 2 | Large slowly moving/rotating gradients (2–3 palette colors) | soft, modern | `background-position`/corner tween 8–15 sec |
| 3 | Floating color blob (2–4 blur circles) | friendly, light | go pallet; drift ±60 px, 4–6 sec |
| 4 | Vivid paper grain/texture (offset mask per frame of t) | organic, print | no random noise — offset from `t` |
| 5 | Light sweep ONCE per segment (light sweep) | premium | not a continuous sweep |
| 6 | Large geometric shapes (negative circles/lines/logos) rotate 20–40 sec per rotation, 2 layers of parallax | brand, strong | shape of the logo/theme |
| 7 | Particles RISE slowly (dust, bubbles, splashes) | warm, lively | not horizontal; opacity ≤ .35 in text pockets |
| 8 | Breathable grid/pattern (scale/opacity 1.0↔1.04, 6–10 sec) | technical, precision | no scrolling |
| 9 | Giant ghost text shifts slowly behind | editorial | low contrast ≥ .12, one style |
| 10 | Photo/illustration theme with Ken Burns + 2 layer parallax | narrative | need a dark gradient on the side of the text |
| 11 | Horizontal flow (streak/lane/range/particle shower) | speed, data | ONLY if theme = speed/flow; already used on two projects in a row → avoid unless in a clearly new way |
| 12 | Alternating palette color fields (0.15–0.3 sec swipe/snap, triggered by objects, UI actions, or taps) | pop, energetic | for colorful brands; each field is filled with flat shapes/moving objects |

Rules: one language per film (maybe two if the setting changes between
segment), written in the style brief on the "background motion" line, separate from
"motion signature" (which moves the OBJECT/text, not the background). This menu
also applies to WebGL §7 backgrounds: gently drifting nebula + breathing camera
is #1, dust rising is #7; "tunnel/rush" is #11. Background never
silence in any scene; background color change (§7b) may be added above
any gesture language.

## 7d. Background surface menu — gradient, glow, texture (not flat)

"Dark ≤ 25 % / light ≥ 80 % under text" is the rule of TEXT BAG,
not the command to make the entire background flat one color. Film accepted
uses a rich background: dark with radial glow on the horizon, light with
soft gradients and blob color palettes. Menu (all from palette tokens; value
free to change):

```css
/* a. glow horizon (gelap) */ background:radial-gradient(70% 42% at 50% 108%,color-mix(in srgb,var(--accent) 34%,transparent),color-mix(in srgb,var(--accent) 12%,transparent) 48%,transparent 70%),linear-gradient(180deg,#05060a,var(--base) 60%,#0b1020);
/* b. duotone diagonal   */ background:linear-gradient(160deg,color-mix(in srgb,var(--accent) 55%,#000) 0%,var(--base) 45%,color-mix(in srgb,var(--accent-lit) 30%,#000) 100%);
/* c. mesh terang (blob) */ background:#F7FAFF; + 3–4 <i> radial-gradient(circle,color-mix(in srgb,var(--accent-lit) 38%,#fff),transparent 66%) berukuran 800–1200 px, drift ±60 px
/* d. spotlight + tint   */ background:radial-gradient(55% 60% at 50% 40%,color-mix(in srgb,var(--accent) 18%,var(--base)),var(--base) 75%);
/* e. langit berlapis    */ background:linear-gradient(180deg,#cfe0f5 0%,#f5efe3 100%); + pita warna tipis 2–3 lapis dengan opacity .2–.4
/* f. tekstur + tint     */ kertas/grain (feTurbulence) di atas a/b/c dengan mix-blend-mode:multiply/overlay, opacity .1–.3
/* g. grainy gradient    */ gradien jenuh 2–3 warna di BENTUK dan latar + lapisan butiran halus di atas semuanya (resep di bawah)
```
Rule: single-color flats only for the "color-block poster" direction (given
fine grain/texture) and "photo flat pop" (the flat terrain is valid because it changes
fast and always filled with flat shapes/moving objects). Each background has ≥ 2 layers (base + light/
texture/blob). The background color is from the theme palette, not pure black/white.

### Grainy gradient (grained gradient)

The popular term is *grainy gradient* or *noisy gradient*: a saturated color gradient
soft plus fine grains evenly distributed. The grain makes the gradient feel print/analog, and
as well as being a dither that prevents banding (stair lines) when the video is compressed.

**Style characteristics**
- Gradients are placed ON THE SHAPE, not just on the background: circles, curves, holes,
  petals, concentric layers. Each shape glows from within then fades into color
  deep/dark; the edges remain sharp, the contents soft.
- A palette of 2–3 far-flung colors (e.g. blue ↔ orange, teal ↔ beige, purple ↔ pink) in
  on the basis of dark or deep colors.
- Smooth monochrome grain throughout the frame (background AND objects), same intensity in brights
  and dark — not big spots, not dust.
- Quiet motion: layer opens/rotates slowly, camera penetrates shape hole, one ball
  a small light guides the eye.

**Recipe**
```html
<svg width="0" height="0" style="position:absolute"><filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" stitchTiles="stitch"/>
  <feColorMatrix type="saturate" values="0"/></filter></svg>
<div class="grain" id="grain"></div>   <!-- lapisan teratas, di atas latar dan objek -->
```
```css
.shape{background:radial-gradient(60% 60% at 50% 30%,var(--c-lit),var(--c-mid) 45%,var(--c-deep) 100%)}
.grain{position:absolute;inset:-60px;pointer-events:none;filter:url(#grain);opacity:.22;mix-blend-mode:overlay}
```
```js
/* butiran hidup yang deterministik: posisi melompat 12× per detik dari t, bukan Math.random */
const grainAt=t=>{const k=Math.floor(t*12);grainEl.style.transform=`translate(${k*37%60-30}px,${k*61%60-30}px)`;};
```
- Dark background: overlay/soft-light, opacity .15–.3. Light background: multiply, opacity .08–.15.
- `baseFrequency` .65–.9 at 1920×1080 gives 1–2 px grain; smoother than that
  lost during encoding.
- WebGL: add at the end of the fragment shader
  `col += (hash(gl_FragCoord.xy + floor(uTime*12.)) - .5) * .06;` — lighter than
  full screen SVG filter.
- Heavy real-time preview with full screen SVG filter: create once 256 px noise tile in
  canvas then use it as repeated `background-image`. For frame-by-frame rendering, both are safe.

**Just in case**
- Fine grain and gradients broken by compression: encode with `-crf 10–12 -tune grain`
  (libx264) or high bitrate, then check the MP4 — not just the browser. The video
  reuploaded at low resolution loses grain and shows banding; details
  the slightly larger ones are more resistant.
- Text pockets remain contrast tested; Small text can be placed above the grain layer so that
  the letters don't look dirty.
- Grainy gradient is a skin, not a framework: the concept and transitions remain from
  the topic-based direction.

##7e. Object rendering style menu — one family per video

Objects (icons, objects, mascots, devices) can be rendered with many material languages.
Choose one family per video, or two if the changes are made into moments (flat form
spins and turns out to be a 3D object). Mixing for no reason feels like a collection of stock assets.

| Render style | Characteristics | How to on the web | Suitable for |
|---|---|---|---|
| Flat solid | fill even color, no shadows, geometric shapes | SVG/CSS | consumer app, education, infographic |
| Flat + color point | Pallet circles of various sizes are scattered, moving elastically around the object | SVG + GSAP | cheerful brand, logo reveal |
| Soft 3D / clay | pastel matte, bold rounded corners, soft shadows | Three.js `MeshStandardMaterial` roughness .7–.9, or image generator output | friendly fintech, education, productivity |
| Glossy 3D | shiny plastic, rim light, environmental reflections | `MeshPhysicalMaterial` clearcoat 1 + envMap | tech, security, gaming |
| Luminous glass/ball | transparent, refracting, luminous core | `MeshPhysicalMaterial` transmission 1 + small bloom | AI, portal, eye guide |
| Isometric | 30° angle, no perspective, neat blocks | CSS isometry transform or orthographic camera | properties, SaaS, process maps |
| Realistic metal/marble | PBR, depth of field, cinematic dark | Three.js PBR + HDRI + DOF, or render/generator imported as layers | awards, luxury, events |
| Neon lines in the dark | thin luminous outline, curved/layered frame | SVG stroke + thin glow, or line Three.js | tech, music, portals |
| Flat character illustration | vector figures, warm colors, thin texture | Layered SVG/PNG | community, service, explainer |

- Realistic objects (metal, marble, devices) are most efficiently created as images/videos from
  generator or 3D render, then animated as layers (parallax, in/out, DOF
  fake). Three.js is required on every film — render at least one real Three.js scene/layer (`qc/three_gate.py`); use it as the main background when it fits, otherwise as a dedicated object or layer.
- The rendering style is written in the style brief and is different from previous projects.

## 8. Icon tiles & UI mockups

**Icon tile** (ONE option presents features, not defaults — full menu at
the topic-based direction; number follows features, not always three): rounded-square ±210px, rim border
2px bright accent, inner glow rising from bottom (radial at 50% 115%), icon
white stroke 3.5–4.5 + `drop-shadow`, label 1–2 words below. Sign in
`back.out(1.9)` stagger 0.15.

**UI Mockup**: `border-radius` big bezel + `overflow:hidden` screen;
fill in the mockup using ORIGINAL PRODUCT FONT & COLOR (not display font) — mockup
rated as "application", not decoration. Living elements in it
(spectrum, number, sparkline) are driven from the same data source as
3D background for consistency. Enter as OBJECT (rising from bottom of frame,
rotateY ±10–24° with parent `perspective`), not as a layout column.

**App/SaaS UI animation** — UI is assembled from components, instantiations (cursor/finger/UI action), data
alive, and the transitions the UI brings (blooming panels, shrinking badges, window carousels):
layout-color-rhythm and motion menu guide in the topic-based direction section "UI Animation
for apps & SaaS".

**The camera follows UI interactions** — so the demo isn't static and it's clear what's being clicked on.
The full UI in the frame with only the cursor moving feels like a still screen recording, and
small clicks are not readable. When a click is important to the story, the camera follows:

1. **Approach before click**: 0.3–0.5 s before the cursor arrives, the camera zooms to the target area
   (scale 1.4–2.2, `power2.inOut` 0.6–0.9 s); target slightly above the center of the frame.
2. **Read click**: cursor stops ±0.2 sec, button pressed (scale .92 → 1), highlight
   thin on buttons; the camera is almost silent when it clicks.
3. **Follow the result**: the camera moves back to the wide or pans to the changing panel
   (0.7–1 s), no jump.
4. **Select, not all**: 1–3 important clicks per round get zoom; just another click on
   wide camera or slow pan. The UI scene is indeed calm (dashboard on display, data
   fill) can be done without zoom. Avoid zooming in and out back and forth faster than
   ±1.5 sec — feeling dizzy.
5. Smooth, no radial blur — different from snap zoom.

```js
/* ui = pembungkus seluruh UI + kursor (position:relative; transform-origin:0 0), berada di dalam
   frame ber-overflow:hidden. target = elemen di dalam ui (ui sebagai offsetParent). */
const camTo=(ui,target,at,{s=1.8,dur=.8,fy=.45}={})=>{
  const W=ui.offsetWidth,H=ui.offsetHeight;
  const cx=target.offsetLeft+target.offsetWidth/2, cy=target.offsetTop+target.offsetHeight/2;
  tl.to(ui,{x:W/2-cx*s,y:H*fy-cy*s,scale:s,duration:dur,ease:'power2.inOut'},at);};
const camWide=(ui,at,dur=.9)=>tl.to(ui,{x:0,y:0,scale:1,duration:dur,ease:'power2.inOut'},at);
/* pola: camTo(ui,btn,T-.5) → klik di T → camWide(ui,T+.6) atau camTo(ui,panelBaru,T+.6,{s:1.3}) */
```
The cursor is INSIDE `ui` so that it expands with the button. Nested targets
in other positioned elements: calculate the position by adding `offsetLeft/Top` to `ui`.

## 9. Live typing & numbers (deterministic)

Typing for text that is actually typed in the world of concepts (messages, commands, searches
which is the core of the product) — not the input box placed in each film.

- Type: `tl.fromTo(o,{i:0},{i:n, ease:'none', onUpdate: el.textContent =
  str.slice(0, Math.round(o.i))})` — NOT setInterval.
- Uptime/counter: `f(t) = base + (t - tStart)`, format in render loop.
- Sparkline/spectrum: number of different sines of upper frequency `t` — cheap,
  looks organic, and reproducible.

## 9b. Video as a footage layer

Motion graphics are not just images and shapes: video clips can be layered like footage
in After Effects — cut, positioned, masked, graded, and animated with elements
other. Existing pages bring the helper `clip()`.

**When is video more powerful than images**
- Real movements as evidence: product screen recordings, people using the product, processes
  walk, atmosphere of the place.
- One pressing moment of 3–8 sec — not a replacement for entire motion design. Text, numbers,
  annotations, and transitions remain animated over/around the clip.
- If a still image explains enough, use an image (lighter, faster export).

**Clip source** (asked by user, same as photo — the topic-based direction "Photo in film")
- Files from users (priority): product screen recordings, brand B-roll, event footage.
- Generated video if approved — check the cost first (video clips are much more expensive than
  image). This skill does not have video tools; only `scripts/image-gen.py` is available
  (`references/imagegen.md`), and it produces a **still image**. For moving clips,
  take it from user or stock, or animate it in code (Ken Burns, parallax,
  shear layer) — is much cheaper and remains deterministic.
- Licensed stock. Factual context (news, history, data): generated clips are labeled
  “illustrations/reconstructions” — do not present as original recordings; real people's faces do not
  generated.

**Format**
- MP4 H.264 (`yuv420p`, `+faststart`) or WebM VP9; without sound (music/VO remains track
  separate); 720p–1080p; cut to the part used so it is light.
```bash
ffmpeg -i sumber.mov -ss 2 -t 6 -vf "scale=1920:-2" -c:v libx264 -pix_fmt yuv420p -crf 20 -movflags +faststart -an assets/klip.mp4
```
- Deliverable becomes `index.html` + `assets/` folder containing clips; mention it to the user.

**Usage pattern** (animate the WRAPPING, not the `<video>`)
- On-device: laptop/phone screen in SaaS film; the camera penetrates the screen.
- Inside the case: photo card, rounded frame, circle, giant letters (`clip-path`/mask).
- Split screen: video on one side, claims/numbers on the other.
- Full screen with layers on top: grade/tint palette (`filter` or layers
  `mix-blend-mode`), vignette, text in contrast pocket (§1b).
- Time: cut `in/out`, `rate` for slow/fast motion, `hold` for final freeze frame.
- In/out transitions are the same as other elements (wipe objects, expand cards, match cut).

**API helper** (present in existing pages, after line `window.OPENER=`)
```html
<div class="clipbox" id="box1"><video id="v1" src="assets/klip.mp4" muted playsinline preload="auto"></video></div>
```
```js
clip($('#v1'), {at:4, in:1.5, out:6, rate:1, hold:false});  // at = detik timeline; in/out = potongan sumber
tl.set('#box1', {autoAlpha:1}, 4);                             // tampilkan pembungkus saat klip mulai
tl.fromTo('#box1', {scale:.8}, {scale:1, duration:1, ease:'power3.out', immediateRender:false}, 4);
```
- Video content follows the timeline clock: when played it is synchronized (correction if the difference is > 0.2 sec),
  when the scrub/pause is searched properly. Don't use the `autoplay`/`loop` attribute and don't
  calling `play()` itself.
- `OPENER.seekFrame(t)` searches the timeline AND waits for the clip frame to be ready; `snap.mjs` and
  `export-frames.mjs` uses it automatically, and waits for `OPENER.clipsReady()` before starting.
- Hide wrapper outside clip range (`autoAlpha`) — outside range, video pauses.

**Just in case**
- At most 2–3 clips appear simultaneously; large invisible clips remain decoded.
- MP4 export is slower because each frame waits for the video decoder.
- A difference of ±1 frame when played in real-time is normal; Export results remain frame precise.
- Check results with `snap.mjs` in the second the clip exists, not just in the browser.

## 10. Trap

| Symptoms | Cause | Medicine |
|---|---|---|
| The entire white frame lights up | low bloom threshold + additive layers | threshold ≥.5; NormalBlending background |
| Elements appear before the animation | CSS selector is more specific than initial-state `opacity:0` | don't write opacity in the specific selector; GSAP which gives the final grade |
| Edit JS "no effect" | browser cache module (heuristic) | `Cache-Control: no-store` servers |
| 3D ornaments become white lines | the flat object is completely rotated along the Y | axis sinus sway, not full rotation |
| Boxed blurred tail | default region filter 110% | x/y -70%, width/height 240% |
| Text "dark/dull" | pile of glow sucking contrast | remove title glow, full white |
| Bright ribbon cuts across text on horizon | grid lines stack at intersection points | fade grid before horizon |
| Scrub produces different images | there is random/accumulation in rendering | see list of prohibitions on determinism |
| Text breaks/wrong width when split | split before font loads | wait `document.fonts.ready` |
| The letter/pill "flash" just before the entrance animation | `tl.set(el,{autoAlpha:1})` then `fromTo(...immediateRender:false)` starting a few frames later — in between the elements appear full | initial state `.ch`, `.hl-t`, punctuation = `opacity:0` IN CSS, not just the wrapper |
| The control/text card vibrates in width as the numbers run | proportional digits (1 is narrower than 8) | `font-variant-numeric:tabular-nums` + `min-width` on the number element |
| Screenshot scrub is one step behind / out of sync | GSAP writes the style lazily on the next tick and the canvas waits for rAF (which is throttled in a hidden tab) | provide `OPENER.seek(t)` = `tl.pause(); tl.time(t); gsap.ticker.tick(); render(t)` and use it from puppeteer/console |
| Stacked text icons even though the geometry gate says clean | gate only checks text element boxes; SVG icons (`<path>`, `<circle>`) are not in the checklist | also measure the `getBoundingClientRect()` of each decorative `<path>`/`<circle>` and compare it to the text box — the bbox is a real SVG path, not an estimate. Double check every time the text position is shifted |
| ASR MP4 results return one foreign sentence that is not in the script | ffmpeg filter label used twice (eg. `[vo]` as sidechain AND amix) → VO disappears from mix, only music bed remains | `asplit=2` before dual use; check the RMS per second first to distinguish an empty mix from a Whisper | hallucination
| The shelf/desk line penetrates the text zone even though the DOM gate geometry is clean | boards and tools are not `[data-solid]`, and the vertical distance between world stages is too tight: the board ABOVE the subject goes into the text zone when the scene zooms small | inter-stage distance ≥ 800 px world, focus point places subject ~1300–1400 on screen, and wall rails aligned with y-board; verify with a cropped image, not just the DOM gate |
| Frame-by-frame rendering stops in the middle (process killed or tool timeout ±7 minutes) and remaining frames are never created | `export-frames.mjs` always starts at 0, and the truncated PNG still has the correct name | add `START=<indeks>` to the export loop, continue rendering in the background, then run a contiguous gate that OPENED each PNG (PIL) before encoding — file count alone does not detect truncated PNGs |
| Text inside world objects (cards, tool panels, lists) moves out of frame when the camera zooms | the text is drawn in the screen layer (PIL) while the object is in the camera transform (skia) — two coordinate spaces, 4 % zoom already shifts the text ~40 px | one source of truth: `cam()` stores `CAM={s,fx,fy}`, the world object uses `sw(x,y)` for position and `sf(sz)` for font size, then `cam_end()` returns CAM to identity. Verify from finished frames, not from code |
| The object reads "floating" even though the story is stuck (plug in socket) | prongs are drawn on the plate and cover the holes themselves → read two pins sticking out in the open space | don't draw prongs when the object sticks (`prongs=False`); slide the body of the object to cover the hole area, prongs only for "loose/semi-loose" conditions |
| Chip/badge text sags even though "it says it's in the middle" | just centered horizontally, or shifted to a fixed number like `y + ukuran * 0.34` | frame size & text position of INK letters (`font.getbbox(ch, anchor="lm")` combined per character); DOM: `display:flex; align-items:center; justify-content:center`; measure the pixels of the finished frame: the difference between the midpoint of the ink vs the frame ≤ 2 px, the rest of the top/bottom are the same |
| One round appears blank / wrong color field even though the camera & code are correct | round boundaries are taken from the beginning of the ASR SEGMENT, even though one sentence can be split into two segments (Whisper cuts in the middle of the sentence: "then walked five minutes" falls in the next segment) → the round starts 2 seconds earlier and the camera is still at another station, so all you see is the grid | take round boundaries from WORD INDEX (`SEGB = [0] + [wt(i) for i in (...)] + [DUR]`), not `segments[k]["start"]`; print `SEGB` on import and match it to the word table |
| `faster_whisper` failed to transcribe mp4 (`TypeError: open() got an unexpected keyword argument 'metadata_errors'`) | the PyAV version on the machine does not match faster-whisper |'s `decode_audio(path)` self-decode: `ffmpeg -af highpass=250,lowpass=3800 -ac 1 -ar 16000` → read with `wave` module → send `np.float32` array to `model.transcribe()` |
| Other worlds are also shifted from the first frame (eg scale 1.035 which should only appear in a later scene) | `fromTo` GSAP renders FROM state since t=0 (`immediateRender` default true) | `immediateRender:false`, or set an explicit initial value via `tl.set` |
| Chip→text distance shrinks until it overlaps at camera push-in (real case of “moisturizer”: −26 px distance) | text overlays that are NOT allowed to be pushed-in actually become CHILDREN of scaled world containers | the text must be SIBLING the scaled world container, not its children; fix = move sentence block out of the world → constant distance |
| "Field of gray in front of figure" when raster head is rotated | image-gen generated head BRINGS OPAQUE BACKGROUND (~230 px square covering face) | check PNG alpha before use (`histogram alpha`); fix with background flood-fill from edges + recalculate bbox in heads.json |
| The overlap probe "hits" the far board/leg | probe using bbox UNION group — raised arm stretches bbox until deceptive | test per leaf element (`querySelectorAll('rect,path,image,...')`) and decompose transformed elements (frame boards vs legs into separate data-qc tags) |
| Two elements that should be spaced read 0 px | Distance is measured from raw code/frame, not finished frame ink | measure from the FINISHED FRAME: `cv2.connectedComponents` for the ink box of each element + `scipy.ndimage.distance_transform_edt` for the tightest spacing; two elements in ONE component = proof of 0 px spacing, not interpretation. Save the gauges in the project `qc/` (`measure.py`, `transcribe.py`, `encode.sh`) — `render.py` doesn't always have an encode mode |
| Final MP4 above 20 MB | first encode too big | **< 20 MB MANDATORY, not free range (BITS CEO 5 Dec 2026)** — above that = failure to submit. Re-encode `libx264 -preset slow -maxrate 2.3M -bufsize 4.6M -pix_fmt yuv420p -c:a copy -movflags +faststart` to a temporary file then `mv` overwrites the final name (immutable name), audio is copied intact, writes `# CATATAN ENCODE : <sebelum> -> <sesudah>` in `output/publish.txt`. Use the HIGHEST crf that still passes 20 MB and the grain is still visible (start with crf 12, decrease gradually) — don't default crf 24 which destroys the grain that the crf recipe 10–12 in §7d protects |
| VO duration varied between trials for the same script | Gemini TTS tempo is unstable (neutral style can be 2.0 words/sec) | write the instruction "brisk" in
| SVG position broken when animated GSAP | transform SVG sets ATTRIBUTES per frame, GSAP animates CSS styles — styles override attributes | don't tween `x/y/scale` SVG; animate the state parameters (numbers in the `ST` object) and apply them in `render()` |
| `import puppeteer` failed to resolve another project's node_modules even though NODE_PATH was set | ESM ignores NODE_PATH | render/QC scripts in projects without node_modules use `createRequire('<proyek-lain>/package.json')` |
| `Runtime.callFunctionOn timed out` when rendering frame-by-frame | `protocolTimeout` default puppeteer 180 s | elevate `protocolTimeout` on `puppeteer.launch` and remove redundant evaluate (fonts are already guaranteed by `OPENER.ready`) |
| The camera is drawn back into the world of the old scene in the middle of the new scene (closing object "missing", empty/micro frame) | tween old camera left behind ("wide back", hold) still writes CAM after `camSet` new scene | when remodeling a scene, delete ALL old tween in that section; debug: expose cam-tween list (filter target CAM via `tl.getChildren`, report `startTime`/`duration`) via `window.__state`, correlate with seek, and match `getBoundingClientRect()` key elements per second with camera model |
| Extreme zoom (2.7–4.8x) / micro objects even though the camera value is reasonable | clamp camera `sc = max(s, H/(2*(WH-fy)), …)` active when world height == last stage cy — last fy too near world edge | world height = cy last stage + margin (fy last + half view + tail); do not equate world height with final stage position |
| The scene boundary falls in the middle of its own sentence (the scene object appears after the world changes) | boundary is locked to `SEG(n).start` even though TTS/ASR splits a long sentence into two segments ASR | read the TEXT of each cue segment, not just the index, before cutting the world; world boundaries from the beginning of the correct sentence |
| The SVG label below the box reads truncated ("AUTHENTIC" to "US") | the label is overwritten by other boxes stacked IN FRONT, not cut off by the edge of the frame | move the label out of the stack direction (x), not up and down y; check the z-order stack first before blaming the camera |
