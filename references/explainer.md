# Explainer — illustrated story, not a promo

For the stage-cartoon direction (flat educational cartoons with characters: one stage per scene, joint rig, zero captions), read [kartun-panggung.md](kartun-panggung.md).
The number of sentences does not determine the number of shots; more camera movement too
not automatically more interesting. The collage recipe section below is an option, isn't it
mandatory pattern for all explainers.

Two common direction examples are below — inspiration, not a menu. Compose the direction from the topic (`bits-video-produksi: references/aturan-bersama.md` §14, `bits-video-produksi: references/gaya-explainers.md`).

| | Cartoon + VO | Visual journalism (photo) |
|---|---|---|
| Suitable for | science/education, ±75 sec, 9:16 | news/geopolitics, ±75 sec, 9:16 |
| Background | textured cream paper + color stains | deep black + thin grain |
| Image | a flat illustration is generated (GPT Image 2) then the background is removed → cutout | original photo freely licensed (Wikimedia Commons, NASA, DVDS) |
| Text | Thick Grotesque Bricolage + Caveat (handwritten) | Barlow Condensed thick + IBM Plex Mono (source label) |
| Accent | color pills (orange/teal/red/mustard), marker scribbles | yellow highlighter, red for warning, dotted line |
| Sound | VO is tied to the timeline | no VO — text carries the story, beat 3–5 sec to read |

Kinetic typography can sell one feeling; an explainer **provides one argument**. Law
anti-PPT still applies, but with two concessions: one scene is allowed
sentence + one number/annotation, and the mockup/map/graph can be "dense" because
read as an image.

## Step zero: confirm the style, ratio, duration, sound

Users often just say "make an explainer about X". If left alone,
the model fabricates force, ratio, AND duration — it could be 10 minutes. Before
write anything, ask ONE question (use your agent's Q&A mechanism
if any; otherwise, write a list and wait for an answer) containing four items.
Skip the section already mentioned by user; if there is a reference video, style
taken from there (the rhythm — see SKILL.md Law #3).

**Direction** (include one line of recommendation from the topic; the six examples below are starting points, not a menu — see `bits-video-produksi: references/aturan-bersama.md` §14 and `bits-video-produksi: references/gaya-explainers.md`):

| Example direction | The taste | Suitable for | Assets |
|---|---|---|---|
| Cartoon collage | cream paper, cutout flat illustration, color pills, handwritten | science education/children, light topics | illustration generated → background removed |
| Visual journalism | black, original photo, yellow highlighter, source tag | news, viral issues, geopolitics | freely licensed photo (Wikimedia/NASA) |
| White catalog | gridded white, photo cutout, mixed typography, scribbles | product, brand, company profile | product/person photo, background removed |
| Vintage sketch | sepia paper, engraving/etching, classic serif, rust annotation | history, biography, discoveries | generated engraving style illustration |
| Continuous action (vector) | flowing world, one subject, numbers within the world, change angles | speed, route, transport, sport, process | 100 % SVG drawn, no generation |
| Stage cartoon | bright flats, one stage per scene, jointed characters in action, machines/water/living plants, no captions | science/social education with character, process & impact, story | vector body & world; generated head → local expression |

Any other combination of the eight axes (materials, composition, motion language, typography, colour/light, depth, rhythm/edit, sound) is equally valid; write the direction and one original mechanism born from the topic in the style brief.

**Four other things in the same question:**

| Hal | Choice | Default if "whatever" |
|---|---|---|
| Ratio | 9:16 (Reels/TikTok/Shorts) · 16:9 (YouTube/screen) · 1:1 | **9:16** |
| Duration | 30 sec · 60 sec · 90 sec | 60 sec |
| VO (narration) | **generate (Gemini TTS)** · record yourself sent later · no VO | without VO, but the script is still written |
| Background music | **yes, made** · send it yourself · without music | **yes, make it** if there is a VO or text that must be read |

BITS default ratio is **9:16 ​​1080×1920, 30 fps** (`alur-video-end-to-end.md`);
16:9 only when the user calls it, and it's a different product (YouTube/screen), right
variants of the same video.

**VO and music are two separate decisions**, not one list. Rules
complete, combination, and default are at `references/voiceover.md` §beginning.

**The VO "generate" option is only valid if there is a Gemini key.** Don't check one
variables only — keys are spread across three places and rotated automatically:

```bash
python3 ~/.hermes/keys/gemini_key.py    # 0 = TTS tidak tersedia
```

`gemini_key.py` reads, sequentially: `$GEMINI_API_KEY` → each
`~/.hermes/keys/*.key` → `GEMINI_API_KEY` in `~/.hermes/.env`. Set
the same key is used bits-affiliate, bits-motion, bits-hyperframes, and
bits-bang-motion. Quota is calculated **per key per model** (±10 TTS requests/day),
so the key that runs out is replaced by the next key — `tts-gemini.py` already
did it myself and printed `(key#N)`.

- **There is a key** → offer as first choice, with good voice
  suggested for the topic (`Kore` firm, `Puck` cheerful, `Charon`
  informative). Don't offer and then quietly fall into "no VO".
- **No key** → do not offer. Mention in the same question that
  TTS is not available on this machine, and offers its own recording as
  instead. Don't ask the user to install the key as the first step
  unless he asks.
- **Key available but quota exhausted** (`RESOURCE_EXHAUSTED` on both models) →
  stop, report, offer to record yourself. Don't shorten the script
  secretly to fit the quota.

If the user selects "generate VO", the flow is binding and fully explained in
`references/voiceover.md`: manuscript approved → `scripts/tts-gemini.py` →
`scripts/asr-words.py` → `scripts/make-cues.mjs` → timeline → audio muxed →
MP4. If he selects "record yourself", the TTS step is skipped and the flow is entered
`asr-words.py` after the audio file is sent.

What is NOT asked: caption (default without) and player (default without,
autoplay + loop).

**The real limits of each option** — don't offer more than you can
done:

| Choice | What really happened | Which remains the task of the user |
|---|---|---|
| VO generate (Gemini TTS) | `scripts/tts-gemini.py` writes `audio/voiceover.wav` from `script.txt` | approve the manuscript first; TTS daily quota |
| VO record yourself | same flow, only via TTS; starting from `scripts/asr-words.py` | record and send files |
| without VO | no narration; timing of `CUES.dur` if any, other than that `DUR0` | — |
| music made | `scripts/make_music.py --duration 60 --out audio/music.wav --brief "<suasana topik>"` produces generative synthetic beds; brief determines scale, timbre, tempo (`--duration` and `--out` mandatory) | — |
| send your own music | the beams are leveled and ducked like a homemade bed | send files and ensure usage rights |

`make_music.py` is the only built-in music source: synthetic,
deterministic, no downloads and no licensing questions. Mention in
submission that the music is synthesized, should not be claimed to be music
licensed. Recipes for ducking, leveling and normalization are in `references/voiceover.md` §7–§8.

**Duration fence:** follow brief and VO duration; default remains concise. Amount
scenes are defined by changing contexts. Some sentences can use
a world of growing activity. Excess material is cut,
not the video is extended. Request "10 minutes" → confirm, then break
per chapter ≤ 90 sec with separate files.

## Submission

There are two paths, selected at step zero. Don't mix them.

**Line A — VO generated (Gemini TTS).** If the user selects this and
`GEMINI_API_KEY` is there, video submitted **already sound**: MP4 with audio
ter-muxed. The plot is in `references/voiceover.md` §1–§7. Submitted:

- `output/<slug>.mp4` — H.264 + AAC, duration = `CUES.dur`
- `output/publish.txt` — ready-to-paste captions for TikTok, Reels, Shorts
  (you write; form and instructions in `references/publish.md`)
- `audio/voiceover.wav`, `audio/music.wav`, `audio/cues.js` — sound order or
  the bed can be replaced without rebuilding
- the final manuscript in the message, not just in the file

Proof of synchronization and geometry of the gate that reads the finished page, isn't it
timeline: `qc/sync_gate.py` (case in `qc/sync-cases.json`) and
`qc/geometry_gate.py` — how to use in `SKILL.md` step 6d and
`references/voiceover.md` §5. The findings are advice: fix the scene, or
write the reason next to the beat.

State the voices used, that the music is synthesized (if used), and
the measured LUFS value of the final mix. If the TTS quota runs out midway,
stop and report — don't submit a silent video as if it were a result
requested. If music is requested but not installed, say so; videos
without the promised music is a shortage, not an option.

**Path B — user records himself.** Wake up with read → submit timing
`index.html` + VO script **in closing message** → ask user to record and
send the file → login flow again in `scripts/asr-words.py` and video
retimed to that audio. Cover example:

> VO script (one paragraph = one scene, numbers written with words):
> 1. …
> 2. …
> Record with your voice — natural speech, ±1 second pause between paragraphs, format
> free wav/mp3 — then send here; I will sync the video to sound
> that.

The same script is saved as `vo-script.md`. Don't just write
"script is in file": the user reads the message, not the folder.

**No sound from the start.** No script, no sound elements in
cover. Don't insert a VO script into a video that requires mute.

**All three lines still submit `output/publish.txt`.** Caption isn't it
complement: without it the user has to write it himself after watching, and that's it
work that should have been done. First measure the finished file
(`ffprobe`, `loudnorm`) for the header, then write the caption — commands and
the rules are in `references/publish.md`.

## Start from the architecture and the topic

There are no starter files. Build the film from `references/architecture.md` and the
approved visual direction. Two motion modes cover most explainers; mix them in one film
when the content calls for it:

| Mode | World | Main movement | Common uses |
|---|---|---|---|
| FLOW | flowing parallax strips, a subject stationary in the frame, world objects passing by | world in motion | continuous action (vector) |
| COLLAGE | paper/photo/white still world containing cutouts & photos, larger than the frame | camera `into` → `settle` → `look` → `home`, then still; assets fly in and keep rocking | collage, visual journalism, white catalog, vintage sketch |

A collage film can use a close-up of asset A → `look` to asset B → `home` (zoom out
complete) → new `say` sentence + `draw` annotation + label → `unsay` → `into`/`settle`
push-through to scene 2 outside the frame (not a faded section).

Scrub trap: `tl.pause(t)` suppresses GSAP callbacks (`suppressEvents`), so
`onUpdate: applyCam` does not run during snapshot/scrub even when playback runs
normally. `seek` must be `tl.pause(t, false)` then `applyCam()`. Writing from scratch
without a camera rig ends almost always in a "fade section".

## A default that is often mistaken

- **Ratio: default 9:16 (1080×1920).** 16:9 (1920×1080) only when user
  call it (YouTube/horizontal) or the reference given is indeed flat.
  Don't assume explainer = horizontal.
- **No player.** Autoplay + loop; scrub panel only `?debug=1`.
- **No subtitles/captions.** Default is no accompanying VO text below
  screen; caption only if the user asks for it. Information is carried by large numbers,
  labels that live within the world (signboards, station signs), and images.
- **Study the reference principle, do not copy the layout device.** Panels
  three columns, bottom subtitle, odometer shape — if the reference uses it,
  that's an example, not a recipe. Take the principle (numbers in the world, subject continues
  move) then make it happen in your own way.
- **The stage is scaled to the window with `position:absolute; left:50%;
  top:50%; transform:translate(-50%,-50%) scale(s)`**, not grid
  `place-items:center` — the grid cells are also as high as the raw stage, so
  the stage was pushed down and cut off.

## Structure learned from reference (not imitated)

Good collage explainers and visual journalism explainers have bones
the same bone, and this bone can be reused:

1. **Hook** = one image + one claim that makes you curious (viral, numbers
   strange, question).
2. **Explicit questions** on screen ("Why so?", "Why this year?").
3. **Visual context**: maps / photos of world locations / illustrations, with labels
   and one red circle at an important point.
4. **Big numbers** that count up, then compare (bar before/after).
5. **Timeline** 2–3 dates, one sentence per date.
6. Self-drawing **chart** (price line, area below it).
7. **Impact on the audience** ("felt in everyday wallets").
8. **Closing that echoes to the hook** + small source list.

Don't take: palette, font, exact layout, mascot, sentences. Replace everything.

## One scene = 3–5 stacked elements (not one image)

Typical failure: each scene is just ONE cutout + one sentence. Even if it's a camera
is already in motion, the audience does not know "what it is like" the thing being told — one
symbols don't explain enough. Good journalistic explainer (±20 beats per
30 sec) using the following pattern:

1. **Accretion per phrase.** Each VO phrase ADDS one element; old elements
   stay in place. The scene is completed with 3–5 elements (maximum 5) which
   together explain: subject (photo/cutout) + evidence (documents, clippings,
   screen) + scale (number or repeating grid) + label/date stamp +
   graffiti. Example "unreadable enemy message" = ship → passing → submarine
   eavesdropping radio → telegram sheet containing constantly changing passwords + stamps
   SECRET → sentence.
2. **Evidence, not decoration.** Choose elements that answer "what it looks like
   form?": typed document with stamp (name of case · GUILTY),
   newspaper clipping with phrase highlighted, source card (media badge + title),
   screen/mockup, date block. Documents are built in HTML (white paper +
   thin border + mono + red italic stamp) — no need to generate.
3. **Repetition for scale.** One image is reproduced to form a grid (photo of school children
   so tens; one engine rotor becomes 12 rotors)
   with stagger `back.out` — more feel than numbers alone. Numbers
   still there, but not the only one.
4. **Photo → document.** The photo zooms out and turns out it's on the cover of a magazine /
   newspapers; a year block appears next to it. One asset, two meanings.
5. **Self-moving elements** (deterministic from `tl.time()`):
   the code letters change and then break down into readable text, the clock hands run to
   midnight, the numbers count up, the judge's gavel knocks.
6. **Fixed one camera per scene**: elements stack in the same area;
   the `look` camera is a little bit (±200 px, z 1–1.15) to welcome the new elements.
   New element = small look, not cut.
7. **Text limit unchanged**: one large sentence + one label per scene.
   Document/stamp/date block/hand note counted OBJECT (read as
image) is not text level — the content is ≤ 3 short lines.
8. **Quick additional assets**: photoreal props "studio product photo,
   isolated on pure white" from `scripts/image-gen.py` (without people's faces
   real) stacked `mix-blend-mode:multiply` — the white background disappears on top
   grid without removing background. Don't put `drop-shadow` on multiply elements
   (the shadow becomes square); the shadow is already in the photo. Archive photo
   intricate background cut with color threshold + transparent margin crop
   (bbox alpha) so that CSS size = content.
9. If you delete the background, you also delete the subject (the ship is gone, what remains
   bow of another ship), don't force it — regenerate with a plain background.

Useful helpers you can write for this direction: `slam` (stamp stomped), `block` (date block revealed from left), `multiply` (grid streak); CSS `.doc`, `.stampblk`, `.pnote`, `.grid`, `.cut.card`.

## Technical recipe

**Stage 9:16**: `#stage` 1080×1920, `fit()` same as 16:9. Title
88–168 px, photo credit 20 px bottom-left.

**Sentence per word** (`say/unsay`): each word `<span class="wd">` (nowrap)
enter `yPercent 60→0, scaleY 1.3→1`, stagger 0.07–0.12, vertical blur;
keywords `<span class="wd hl"><i></i>kata</span>` — `<i>` are
the highlighter is `scaleX 0→1` from the left AFTER the words are finished
(`hlAt`). Phrases that must be able to break lines should NOT be made into one `.wd`
(that's why the text spills out of the frame at 9:16).

**Photo** (`photo(sel, at, end, {from,to,x,y})`): `object-fit:cover`, enter
with directional blur, then Ken Burns `scale 1→1.12–1.25` + shift a bit
throughout the scene (`ease:'none'`). Dark gradient on top/bottom (`.dim`,
`.top`) so that the text contrasts. Light grain `mix-blend-mode:overlay`.

**Cutout illustration** (`enter/leave`): entry from the bottom with overshoot
`back.out(1.4)`, drop-shadow in wrapper element. Color filter (grayscale)
put it in `<img>`, not in the wrapper — `blurTween` writes `filter` on
wrapping and removing other filters.

**SVG Annotation** (`draw`): `strokeDasharray = L`, `strokeDashoffset L→0`.
Set `opacity:0` to the start second — a rounded linecap at length 0 appears
as a stray point. Dotted lines cannot use dashoffset (will
"walking"); use `clip-path: inset()` opened from the left (`drawDash`).

**Map**: public domain satellite imagery (NASA MODIS/Worldview) as basis +
`.tag` mono label with yellow left line + red circle + dash
path. More honest and faster than drawing maps yourself.

**Line graph**: calculate points from data in JS, `path` drawn with
dashoffset, fade-in gradient area after, stagger pop data points, labels
only for 2–3 important points (start, peak, end).

**Large numbers**: tween object `{v}` → `textContent = Math.round(v)`;
`font-variant-numeric: tabular-nums`.

**Tint per scene**: full-frame `.tint` (night/cold/dark) layer on
in `#world`, tweaked opacity — cheap and instantly changes the mood.

**Cut between scenes** (`cut`): world push 1.05× then new scene
born 1.08–1.12× and settles to 1 in 0.8 s; old elements out to
top with blur WHILE the new one enters. The camera keeps breathing in between.

**Retime to VO that comes later** — two ways, choose by precision
what is needed:

*Per-word (recommended if VO is available as a file).* Normal path in
`references/voiceover.md` §3–§5: `scripts/asr-words.py` →
`scripts/make-cues.mjs` → `saySync()` reads `CUES`. This is what is used when
Voice is generated with TTS or user sends clean recording.

*Per-pause (no ASR).* No ffmpeg: open `scripts/vo-pauses.html`, select
the audio, copy `SEG` (start of each speech snippet), `PARA` (start of each
paragraph = scene) and `DUR`; the number is identical to `silencedetect` (threshold
-30 dB relative peak, delay >= 0.45 sec, paragraph >= 0.8 sec; change if VO
noisy). The result is just scene boundaries — the text still comes in with stagger, no
per say. Label this as approximate sync when submitting.

Steps:
don't rewrite build(). Wrap `tl.to/fromTo/set` with mapping
linear position per scene `T(t)` from old scene boundary (OLD) to start
paragraph VO (NEW, from silencedetect pause ≥0.9 sec; noisy VO need
threshold −25 dB). Tween duration is fixed; only the position is stretched. Transition
push-through is calculated directly at the new time (`T(cut)-.9`) so that it is constant
precision. One VO file is easier than eight clips.

**VO tied to timeline** (if any): `<audio>` per clip + `syncAudio()` in
loop rAF: when timeline play and `t` are in the clip range → `currentTime =
t - start`, play; if not → pause. Need a "Start" button first because
autoplay. The duration of the scene follows the duration of the clip (measure it first with ffprobe).

## Image source

- **Generated** (cartoon): `scripts/image-gen.py` — fallback chain
  `phoenix → flux2dev → lucid → schnell → pollinations`, the order is set
  from measurements (see `references/imagegen.md`). One style block for all
  assets ("flat vector, thick brown outline, warm colors, plain white background");
  generate in one batch so the style is uniform, then cut the background.
  `--size 1080x1920` only obeys `phoenix` and `lucid`; another model answered
  1024² and the script enlarges it. Mention the model used in the submission.
- **Original photo** (journalism): Wikimedia Commons API
  `action=query&generator=search&gsrnamespace=6&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1920`
  → check `LicenseShortName` (Public domain / CC BY / CC BY-SA), download thumb
  1920 px, write credits on screen. NASA (MODIS/Worldview) and DVIDS/DoD
  public domain. Don't use news/TV screenshots.
- If you don't have a photo of the exact location, use a similar photo and label it
  “illustration” — don't pretend.
- **Complementary video**: 3–8 sec clip as layer footage (`techniques.md` §9b) — from user,
  licensed stock, or generated via MCP if approved ("illustrated/reconstructed" label on
  factual topics). The fixed clip is wrapped in the scene design: cards, frames, annotations, numbers.

## The named entity MUST appear (crucial rule)

A common failure: the company name is mentioned without the company photo, name
the inventor is called without his face, "17 factories" without his factory, the product is called
without the packaging — the viewer cannot associate the words with the image. Procedure:

1. From the script, write **list of entities**: people, companies, buildings/cities,
   products/variants, events. Each entity = one image in the scene.
2. Source order: license-free photos (Commons/NASA) → official photos from the site
   product/article (`og:image` page, credits listed) → post photo
   user → generate photoreals labeled "illustrations" for places/objects only
   generic (factories, production lines), **never** for real people's faces.
3. Photos of people from composites/memes (e.g. viral screenshots) may be cropped
   and removed the background to create a cutout — the result actually fits the style
   collage. Include the source.
4. If all else fails, ask the user before using the silhouette/placeholder.

## Readability on mobile (hard rule)

The 22 px illustration captions and 26 px name sub-labels are barely readable,
especially on mobile. 9:16 video watched on a ±6 inch screen,
and the safe-area scale of 0.78 zooms things out again. MINIMUM size on
1080 px stage (before safe-scale):

Minimum measured by **cap height**, not font size: 2.5% of the short side
(27 px cap at 1080) for supporting text, 4% (43 px cap) for main text.
The px numbers below are an example at a capRatio of 0.72:

| text type | minimum |
|---|---|
| body copy / caption | 44 px |
| name tag, year | 38 px (sub-label 38 px) |
| credit/source | 38 px, sufficient contrast (opacity ≥ .6) |
| handwritten annotation | 48 px |
| title | 100 px and above |

If you use the safe-scale, multiply 1/0.78 first. No text below
38 px, point. If there is information that "doesn't fit", break it to another scene
or throw it away — not reduce it.

## Variations, not fixed patterns

Two habits that make videos feel "just the same":

- **Ghost text / big year numbers**: choose ONE style for one video
  (the outline in one scene and the content in another scene don't feel right
  consistent) — and make sure it's visible: transparent fill ≥ .18–.25, don't
  .08–.12 because it blends into the background. Other styles (outline, blur, cropped
  edges) are used in other videos, not mixed in one video.
- **Circles / annotations** do not have to be dotted. Alternating: solid line
  thin, accent color lines, double lines, corner squares, underhand lines,
  or no circle at all.

## Assets should feel alive

Cutout swing of ±10 px over 2 sec looks static. Minimums:
swing ±22–28 px with duration 1.3–1.8 s (`sine.inOut`, yoyo), plus
a small rotation of ±1.5° and a slow 1→1.06 scale growth throughout the scene,
and shift x by a few dozen px. Give different phases/durations per object so that
not synchronously. For large objects (ships, cities) add directional motion
(sail, push camera) with `ease:'none'`.

## Collage camera recipe: close-up → pan → zoom out

General shot size principles for all types of video are in `techniques.md` §3b.
Here's one recipe for a text collage. For character/process animation, the camera can
stay, follow the subject, or navigate the system after the initial reveal. Don't
impose this prescription on each segment; use narrative needs as an excuse.

This recipe addresses three common failures: (a) just animation
"Incoming elements, outgoing elements" feels PPT; (b) after the camera zooms out then
pushing again to note, "other info truncated"; and cuts directly from
wide to close-up "seems abrupt because the background suddenly zooms in".

- Rig `#world` = camera: state `C={x,y,z}` (focus point in coordinates
  scene + zoom), applied each frame: `transformOrigin:'0 0'; scale:z;
  x:540-sx*z; y:960-sy*z` with (sx,sy) focus point after safe-scale.
  Helper `look(at,x,y,z,dur,ease)`; `HOME` = identity position (center of frame,
  z 1) — count from safe-scale, not original (540,960).
- **Pattern per scene**: born in close-up of first asset (z ≈ 1.4, settles
  to 1.32) → slide to the second asset while it is logged in → zoom out to HOME when
  title appears → **stays** in HOME until transition. No more encouragement
  after zooming out; notes/routes simply have animated elements.
- **Transition = push-through** (not jump): 0.9 sec before cut, old element
  is gone and the camera pushes (`power2.in`) to the first asset point of the scene
  next; right in the cut of the newborn scene in that framing and camera
  settles (`power3.out`). The continuous background makes the cuts imperceptible.
  The first asset must be entered ≤ 0.1 sec after the cut so that there is no close-up
  empty.
- **Mandatory sequence: zoom out FINISH first, then the text appears.** Reason:
  text that was born simultaneously (or earlier) with zoom out "feels
  truncated." Title, body, year label, hand notes — everything
  scheduled ≥ 0.1 sec after `home()` completes. Zoom out is short
  (1.0–1.2 sec) so that there is still reading time; if it doesn't fit, throw one away
  sentence (the opening sentence that VO has brought is the first candidate).
- Panorama (city, ship): pan recedes 2.5–3 sec at z 1.3–1.5, then to
  HOME. Objects entering from the side are "greeted" by the camera which moves along.
- Mandatory: the background/paper is much wider than the frame (`inset:-1400px`) and
  vignette OUTSIDE the rig; do not stack other tween scales on the rig (camera
  breathing is replaced by this choreography).

## Social formats (IG Reels / TikTok / Shorts)

- **Safe area**: wrap all scenes in `.safe{transform:scale(.78);
  transform-origin:50% 45%}` → margin top ±190 px, bottom ±230 px on
  1080×1920 so that captions/navigation are not covered. The grid/background remains full.
- **No controls**: no Play overlay or slider. R = replay,
  space = pause. `?clean=1` remains for rendering.
- **Sound must be heard from the start.** Browsers block audio autoplay without
  gesture (also in `file://`), and the user considers "sound not appearing"
  as a bug. Two layers:
  1. On page: try `vo.play()`; if successful → play from 0 sounds.
  2. If rejected: **DO NOT start without sound** — hold at the start frame with
     a small prompt "tap/press any key", then the first gesture
     starts video + sound together from 0. (Plays visual first then
     restart when tapped feels like the sound is gone.)
  Do not create launcher files (`.cmd`, `.bat`, shell scripts) to force
  autoplay — deliverable is simply `index.html` (+`assets/`). Trick
  play-muted-then-unmute also doesn't work: unmute without fixed gesture
  blocked.

## Fact

Mandatory news explainer source: search first (EIA/official institutions, major media,
Wikipedia Current Events for dates), maintain a list of sources in the README
and display the summary in the closing card. Unverified figures
not shown — write qualitative claims only.

## A trap that has already occurred

| Symptoms | Cause | Medicine |
|---|---|---|
| Sentences spill out of frame 9:16 | one long phrase made into one `.wd` nowrap | broken per word |
| Phone mockup covers the 3rd row of the title | cell phone position calculated for 2 row title | measure the height of the original title, mobile from ≥ 60 px below it |
| The cutout remains colored even though it is grayscaled | `blurTween` overrides `filter` wrapper | color filters in `<img>` |
| Stray red dot before the stroke is drawn | round linecap on dash length 0 | `opacity:0` to `draw` start |
| WebGL canvas background not needed for the look | 2D explainer | Three.js is still required on every film: render at least one real THREE scene/layer (`qc/three_gate.py`), not a comment or package import |


## Direction example: "white catalog" (photo cutout on white background)

Style features: thin gridded white background, product cutouts, objects flying past
lens, dotted circle, script typography + italic bold sans.
Suitable for product or brand explainers (±60 sec, 9:16, no VO) with color
and real photos — not black-and-white, not cartoons.

- `#fff` background + `rgba(0,0,0,.07)` 120 px grid faded to the edges (mask
  radial). No grain, no vignette — clean.
- **Cutout** = Commons photo with background removed (download first, then cut
  with color threshold; plain backgrounds are easier than complex backgrounds).
  Two-layer shadow `drop-shadow` (far soft + near sheer).
- **Supporting properties** (chopsticks, globe, noodle blocks) can be generated photoreal
  "studio product photo, isolated on pure white" via `scripts/image-gen.py`,
  then the background is removed.
- **Mixed typography** per beat: script (Caveat) for connector ("see
  how", "then..."), sans 900 for subject, italic 900 for number/claim,
  small gray body copy.
  Enter: script `scale .7→1 back.out`, bold from left with horizontal blur,
  body per line.
- **Dotted circle** around main object: fixed `stroke-dasharray`,
  drawn with `clip-path: inset()` from the left (not dashoffset).
- **Object through lens** (`pass`): large cutout flying diagonally with blur
  constant horizontal, 1.2–1.3 sec, then disappear — used 1–2× per scene.
- SVG world map opacity ~.16 + red dots + route dashes.
- Pitfall: high cutouts (portrait photos) easily crash into body copy — do the math
  height of photo ratio; put body copy ABOVE the map/object if necessary.
- **Evidence elements** (explainer of historical figures ±50 sec, 9:16, VO): photo card
  (`.cut.card`: 16 px white-framed archive photo, light grayscale),
  document type (`.doc`: title Inter wide space + Plex Mono + stamp
  `.stamp` red/green stomped `slam`), date block (`.stampblk`
  black/yellow exposed `block`), hand note (`.pnote` Caveat di
  cream paper), repeating grid (`.grid` + `multiply`), SVG clock with
  tween needles `rotation` + `svgOrigin`. See the section "One scene =
  3–5 elements".
- 9:16: W=1080, H=1920, wrap `#world` in `.safe` (scale .78);
scene area 1080×1920 arranged on the globe (distance 1600 px horizontally, 2400–3000
  px decreased so that the rest of the cutout of the previous scene is not visible), paper
  The grid is made 14000×12500 px so that all areas are covered.


## Direction example: "vintage sketchbook" (sepia engraving on old paper)

Used for historical explainer (steam engine, 64 sec, 9:16, no sound).

- All images are generated in one batch with the same prompt prefix:
  "Vintage 19th-century copperplate engraving illustration, fine sepia ink
  cross-hatching, etching style … isolated on a plain white background, no
  text, no border". Portraits of historical figures: "engraved portrait … bust inside an
  oval" — say the era/profession, not the name, then label the name on the screen and
  credit "engraving style illustration".
- The background is removed (remove background) then the cutout is installed using
  `mix-blend-mode:multiply` on paper texture (also generated, 9:16)
  so that the ink "soaks" into the paper; shadows only for large objects.
- Typography: bold display serif (Playfair Display 900) + Garamond italic
  for connecting sentences + spaced small-caps (Cinzel) for year/year labels
  name; rust-colored handwritten annotations; transparent gold highlighter.
- Large year as "ghost" outline above, label "Place · Year" on
  underneath — it's a timeline without a timeline.
- Rate limit generator (max 4 jobs simultaneously): send remove-background
  in stages 3–4 at a time.


## Direction example: “continuous action” — one subject that never stops

The cure for explainers who "feel like PPT slides" even though they have a camera
choreographed. Example pattern: high-speed sports explainer (illus
flat, 16:9): all facts are presented WITHOUT stopping the action. Can be 100%
procedurally drawn SVG vectors in JS (without generated images) — precisely
that's what gives After Effects motion graphics a feel.

Principles (order of importance):

1. **One hero, from second 0 to the end.** Main subject (athlete, train,
   motorbike, courier) never leaves the frame. What has changed is the WORLD in
   surroundings, not the subject. If there are 10 scenes, the hero is present in 10 of them.
2. **Always moving.** Flowing background (parallax 2–3 layers, looping), available
   speed lines, sparks/dust/smoke particles, the subject itself swaying
   smooth. There isn't a single second of complete silence — even when the numbers are big
   being read.
3. **Numbers are stage props, not overlays.** Large numbers stand on
   in the world (behind the subject, with depth parallax), then the subject
   CROSSED IN FRONT OF HIM and swept the figure out. Numbers that change
   (35 → 43) rotates like the odometer is in place, not fade in/out.
4. **The viewpoint changes, the subject remains in the center.** Side → front
   (head-on) → tilts following the bend (the whole world is rotated 8–15°) →
   top (top-down). Change of angle = change of scene; no need to cut.
5. **Change of palette = change of pace.** As the story picks up (pace,
   danger), background changes color in 0.3 sec + motion blur; fixed subject.
   Returns to the original palette when the tempo drops.
6. **Comparison remains in the same world** (comparative figures
   standing in the background, the comparison object passes on another path), not the screen
   split into panels — splitting the screen feels "template" and stops
   world.
7. **Text only two levels: big numbers + world labels.** No subtitles
   (see "Frequently mistaken defaults"); no kicker/body/badge.

Technical recipe (HTML + GSAP):

- Hero = multiple PNG layers (body, head/helmet, vehicle, shadow)
  in one `#hero` so that each part can have its own sway
  (`yoyo` ±6–10 px with different periods) + `#hero` nudged ±25 px.
- Background = 2–3 wide strips (`width:300%`) with `x` looping
  (`repeat:-1`, `ease:'none'`); rear layer speed ½ of the front.
  Change "places" by changing the contents of the strip when it is outside the frame.
- World numbers: elements in layer `.deep` (scale .9, motion ¾ speed
  foreground) so that the foreground subject covers it as it passes.
  Odometer: two `<span>` stacked in `overflow:hidden`, tween `y`.
- Change angles: prepare 2–3 sets of hero images (side/front/top).
  generated in one batch with the same style; when changing, whip 0.25 sec
  (direction motion blur + shift 60 px) then the next set is already moving.
- Bend: `rotate` all over `#world` 8–15° for 1.5 sec, subject follows
  tilt a little more (lead 3–5°).
- Palette: all colors via CSS variables; tween `--bg`, `--ink` with gsap
  (registerPlugin is not necessary; tween object then `style.setProperty`).
- World objects are given `t0` (enter) and `t1` (discard) so that mountains/portals
  what has been "penetrated" does not remain depicted in front of the subject.
- Hiding one view with `visibility:hidden` DOES NOT hide
  child SVG that has its own attribute `visibility="visible"` — child attribute
  defeats the parent, the object "sees through" to another view (the map marker appears in
  above the side train, and it looks blurry because the old view is still filtered).
  To display the child, DELETE its attribute (`removeAttribute('visibility')`),
  don't set 'visible'.
- "Floating" building/platform: canopy + thin pole only without walls
  behind the subject and the floor in front of the wheels. Give the windowed walls a layer
  rear and platform floor on the front layer covering the bogie.
- A group of SVGs that are scaled/rotated from their local (0,0) points (trains that
  approaching, slanted subject): write attribute `transform` directly
  (`translate(x y) scale(s)`), do not `gsap.set` — `transformOrigin` GSAP
  measured from the element's bounding box and `svgOrigin` from global coordinates,
  so that objects jump or disappear when small.
- Fixed text size following "Readability on mobile" rules.

**Plant of view MUST change.** "Subject from the side + text" from the beginning
Until the end it feels static and monotonous even though the background is flowing and the camera
move. Rules: no three consecutive scenes with
the same angle, and each new fact can ideally be its own "instrument."
Proven angular catalog (all vectors, all from the same rig):

| Facts | Angles / instruments |
|---|---|
| opening & closing | side (visual anchor — only here the subject may “just pass by”) |
| speed | driver's cabin: speedometer needle sweeps + digital numbers follow, rail flows across the windshield |
| route / distance / stopping point | map simulation: drawn route, walking markers, pop points, initial zoom camera → entire route |
| terrain / tunnels / climbs | elevation profiles (contour graphs), routes cutting through hills, tunnels as hollow segments, longest highlighted then zoomed in |
| time comparison | race on the map: three markers set off at the same time on their respective paths, an hour's run, the winner arrives when the others are only ¼ of the way — not a panel |
| quantity / capacity | interior: perspective cabin aisle, rows of sequentially lit seats, windows with flowing views |
| proximity / scale | front view: the subject approaches from the vanishing point until it fills the frame |

Delicious order: side → cabin → map → profile → map race → front →
interior → side. Each view = one `<div class="view">` containing SVG
itself, replaced with whip (blur + shift 0.3 sec); render each view fixed
pure function of time & world distance are the same, so VO sync is not
interrupted when the view is changed.

The cheapest monotony breaker if you only have one: **map simulation
route**. Stylized vector map (coastline, river, reservoir, mountain icon, road
thin toll, city blob, compass + scale), routes are drawn with
`stroke-dasharray = panjang` and `dashoffset` follow the progress; marker
the subject moves via `getPointAtLength` and is rotated following the tangent;
stations/points "pop" (scale 0→1 with slight overshoot) as they progress
past a fraction of its length; the map camera starts zooming 2–2.5× at the starting point,
following the marker, then easing into the rest of the route (`translate(center)
scale(z) translate(-cx -cy)` calculated from progress). Total number (distance,
time) appears after zooming out. Without this, "subject + text" from the beginning
Until the end it still feels static even though the background is flowing.

The side camera also has to "breathe": a series of keyframes
`[t, zoom, cx, cy]` (push in 1.06–1.12× at key moment: numbers
large, tunnel portal, arrival) + slow ±0.6 % oscillation, applied
on a single `<g>` wrapping the SVG content — not on the HTML text stuck in
camera.

Trap: if the hero changes image every scene (new pose, new color),
the “one subject” effect is lost — keep the silhouette, color and position in the frame. And
do not interrupt the background to read the text; just slow it down to 40%.
