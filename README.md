<div align="center">

<img src="icon.svg" width="112" alt="BITS Bang Motion icon">

# BITS Bang Motion

**An agent skill that turns your AI coding agent into a motion designer.**<br>
Kinetic typography (default) and explainers — built as a single `index.html` that plays like video, not like slides.

[![Version](https://img.shields.io/badge/version-1.22.1-2f6fd6?style=flat-square)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fa34d?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-1c2a4a?style=flat-square)](#install)
[![Works with](https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Gemini%20CLI%20%C2%B7%20Cursor-7a5af5?style=flat-square)](#install)

<img src="docs/gallery/hero.jpg" alt="Example visual directions BITS Bang Motion can compose: grainy gradient, SaaS UI tour, flat pop with photos, visual journalism, continuous action, cartoon collage" width="100%">

[What you can make](#what-you-can-make) · [Style gallery](#style-gallery) · [Workflow](#recommended-workflow) · [Example prompts](#example-prompts) · [Install](#install) · [FAQ](#faq)

</div>

---

## Why

Ask an AI agent for "a video" and you usually get **slides**: one section per idea, a title, a photo, a fade between them. BITS Bang Motion encodes what a working motion designer insists on — one continuous world, a camera that actually moves, a subject that persists, text that lives inside the scene — as **rules an agent can check in its own code**, plus architecture guidance derived from the topic.

It also stops every project from looking the same. The look is **derived from the topic and your brand** through a required style brief, the visual direction is **composed from eight axes**, and nothing is inherited from a template or copied from a reference; there are no starter files.

## What you can make

| | Output | Typical length |
|---|---|---|
| 🔤 **Kinetic typography** — default | lyric-style statements, announcements, manifestos, events | 15–60 s |
| 🧭 **Explainers** | any visual direction composed for the topic, voice-over generated with Gemini TTS or supplied by you, 16:9 or 9:16 | 30–90 s |
| 🎥 **Video layers** | your own or generated clips placed like footage — inside devices, frames, and masks, locked to the timeline | — |
| 🎞️ **After Effects builds** | cartoon explainers built directly inside AE through the Higgsfield MCP bridge | — |

Every deliverable is one `index.html`: double-click to play, autoplay + loop, `?debug=1` for a scrub bar, and an optional frame-by-frame export to MP4.

## Style gallery

> Each frame below is a **single static scene** built for this README with **fictional brands and data**. The portrait, product photos, port photo, engraving, and cartoon cutouts were generated with GPT Image 2.5; everything else is HTML, CSS, and SVG. Real projects take their palette, type, and imagery from your brand.

<table>
<tr>
<td width="50%"><img src="docs/gallery/01-grainy-gradient.jpg" alt="Grainy gradient visual direction"><br><b>Grainy gradient</b> · visual direction<br><sub>Glowing layered shapes, soft grain, a camera that travels through them. Tech, AI, music, premium launches.</sub></td>
<td width="50%"><img src="docs/gallery/02-kinetic-colorblock.jpg" alt="Kinetic typography in poster color-block"><br><b>Poster color-block</b> · kinetic typography<br><sub>Huge cropped words, solid color fields that slam in on the beat. Events, music, launches.</sub></td>
</tr>
<tr>
<td><img src="docs/gallery/03-saas-ui-tour.jpg" alt="SaaS product tour"><br><b>Product tour with claims</b> · SaaS demo<br><sub>Real UI lifted out of the dashboard, the camera zooms into what gets clicked. SaaS, dashboards, B2B.</sub></td>
<td><img src="docs/gallery/04-flat-vector.jpg" alt="Flat vector illustration promo"><br><b>Flat vector illustration</b> · promo<br><sub>Solid fills, stylized hands, UI drawn flat, shapes with gentle overshoot. Fintech, consumer apps.</sub></td>
</tr>
<tr>
<td><img src="docs/gallery/07-flat-pop-photo.jpg" alt="Flat pop with photos promo"><br><b>Flat pop with photos</b> · promo<br><sub>Photo cutouts popping in, stickers, brand color fields that change with a visible trigger. Consumer apps, campaigns.</sub></td>
<td><img src="docs/gallery/05-continuous-action.jpg" alt="Continuous action explainer"><br><b>Continuous action</b> · explainer<br><sub>One subject that never stops, numbers and maps living inside the world. Speed, routes, processes.</sub></td>
</tr>
<tr>
<td><img src="docs/gallery/09-visual-journalism.jpg" alt="Visual journalism explainer"><br><b>Visual journalism</b> · explainer<br><sub>Black ground, real photos with source tags, highlighter, dashed annotations. News, current issues.</sub></td>
<td><img src="docs/gallery/08-white-catalog.jpg" alt="White catalog explainer"><br><b>White catalog</b> · explainer<br><sub>White grid, product cutouts, mixed script and heavy sans. Products, brands.</sub></td>
</tr>
<tr>
<td><img src="docs/gallery/10-vintage-sketch.jpg" alt="Vintage sketch explainer"><br><b>Vintage sketch</b> · explainer<br><sub>Sepia paper, engraving art, classic serifs, rust notes. History, biography.</sub></td>
<td><img src="docs/gallery/11-cartoon-collage.jpg" alt="Cartoon collage explainer"><br><b>Cartoon collage</b> · explainer<br><sub>Cream paper, flat illustration cutouts, color pills, handwriting. Science, education.</sub></td>
</tr>
<tr>
<td><img src="docs/gallery/06-cartoon-stage.jpg" alt="Cartoon stage explainer"><br><b>Cartoon stage</b> · explainer<br><sub>One living stage per scene, jointed characters, no captions. Education with characters.</sub></td>
<td><img src="docs/gallery/12-more-combinations.jpg" alt="Style brief with three concept candidates and one recommended pick"><br><b>…and many more</b><br><sub>10 styles × 19 concepts × 9 render families — three candidates, one pick.</sub></td>
</tr>
</table>

## The menus behind the looks

<details>
<summary><b>10 style directions</b> — the skin, derived from your brand</summary>

| Direction | Background | Typography | Signature motion | Good for |
|---|---|---|---|---|
| Cinematic dark | near-black gradient, particles, bloom only on objects | bold clean grotesk | push-through, light in front of the lens | creative tools, gaming, tech |
| Poster color-block | large solid color fields changing per scene | ultra-heavy display, giant cropped letters | block wipes, text slamming the frame edge | consumer apps, music, events |
| Editorial light | white/cream, generous space, hairlines | display serif + small grotesk | calm slides, lines that draw | productivity, finance, SaaS |
| Paper & print | paper texture, collage, stamps, tape | handwriting + serif | objects flying in and landing | education, community, food |
| Retro / analog | faded color, grain, scanlines | 70s–90s geometric | controlled glitch, rough zoom, freeze | nostalgia, music, entertainment |
| Brutalist mono | black and white, hard grid | monospace + condensed | hard cuts, shifting blocks, blinking cursor | developer tools |
| Pastel playful | stacked pastels, big round shapes | heavy rounded sans | elastic bounce, blooming shapes | kids, health, lifestyle |
| Luxury dark | black + gold/bronze, soft shadows | tall wide-tracked serif | slow motion, sweeping light, depth | fashion, automotive, property |
| Flat pop with photos | neutral light alternating with solid brand fields | rounded heavy sans + giant cropped words | cutouts popping in, stickers, fields snapping on the beat | consumer apps, fintech, e-commerce |
| Grainy gradient | deep base, saturated glowing shapes, fine grain | small clean grotesk or minimal heavy display | layers opening, camera through the shape, a guiding orb | tech, AI, music, creative launches |

</details>

<details>
<summary><b>Visual direction examples</b> — starting points, not a menu</summary>

| Direction example | Look | Best for |
|---|---|---|
| Continuous action | flowing vector world, one subject that never leaves, changing viewpoints | speed, routes, processes |
| Cartoon collage | cream paper, flat illustration cutouts, handwriting, color pills | science, education |
| Visual journalism | black, real photos with source tags, highlighter, dashed annotations | news, current issues |
| White catalog | white grid, photo cutouts, mixed typography, scribbles | products, brands |
| Vintage sketch | sepia paper, engraving art, classic serifs, rust annotations | history, biography |
| Cartoon stage | one stage per scene, jointed characters, no captions | education with characters |
| …and any combination | the eight axes and 24 examples in `bits-video-produksi: references/gaya-explainers.md` | any topic — the agent composes the direction |

</details>

## Recommended workflow

```mermaid
flowchart LR
  A[Brief<br>product, logo, audience,<br>length, ratio] --> B[Style brief<br>3 concept candidates,<br>palette with sources]
  B --> C{You approve}
  C --> D[Assets<br>your photos & logo<br>or generated via MCP]
  D --> E[Build<br>index.html]
  E --> F[Verify frames<br>snap.mjs / ?debug=1]
  F --> G[Your feedback]
  G --> E
  G --> H[Deliver<br>HTML · MP4 · voice-over sync]
```

1. **Brief the agent.** Name the product, attach the logo or site, say who it is for, the length, and the ratio. Mention a style if you have one in mind — the name is enough.
2. **Approve the style brief.** The agent answers with a visual direction composed from the topic (axes + original mechanism), palette sources, typography preset, and motion language. Change anything before a line of code is written.
3. **Settle the assets.** Your own photos and logo come first. If you have none, the agent can generate them through an image MCP (fictional faces, logos added in code) — or pick a concept that needs no photos.
4. **Let it build.** You get one `index.html`. The agent captures key seconds and checks them against the rules before handing over.
5. **Review and iterate.** Open it, scrub with `?debug=1`, and describe what feels off. Feedback lands on the same file.
6. **Deliver.** Keep the HTML, or export MP4 with `scripts/export-frames.mjs`, then write `output/publish.txt` — the caption package, measured from the finished file. With a voice-over the timeline syncs word by word: generate one with Gemini TTS, or send your own recording.

> **Tip:** start each new video in a **new chat**. The skill is read when it is first invoked, and a long chat keeps earlier decisions in context.

## Example prompts

```text
Make a 20-second kinetic typography video from our festival announcement: "City of Sound, 3 nights, 48 stages". Loud, poster color-block.
```
```text
Explain how a container port works in 60 seconds, visual direction built from the topic (blueprint + paper diorama), 16:9.
```
```text
Kinetic typography for a note-taking app launch — typography as the subject, 9:16, 20 seconds, with a Three.js scene as one beat.
```
```text
Kinetic typography for our festival announcement: "City of Sound, 3 nights, 48 stages". Loud, color-block.
```
```text
Explain how a container port works in 60 seconds, visual journalism direction, with voice-over.
```
```text
Kinetic typography explainer about why volcanoes erupt, 9:16, artwork built from the topic with a real Three.js scene.
```
```text
A cartoon explainer on why volcanoes erupt, for kids, 9:16, I will send a voice-over later.
```

**Getting better results**

- Describe the *direction and topic*, not a scene list. A reference gives a mood, not a scene order to copy.
- Hand over real brand material — logo, site, app screenshots, photos. The palette and shapes are derived from it.
- Want one specific moment? Ask for it explicitly; otherwise the agent composes new ones.
- Keep text short. Kinetic typography carries one argument; an explainer builds one case.

## Install and update

BITS Bang Motion follows the open **Agent Skills** layout: a folder with `SKILL.md` (YAML frontmatter + instructions), `references/`, `scripts/` and `qc/`. It also ships as a Claude Code **plugin**. Install one copy per machine.

### opencode CLI

```bash
git clone https://github.com/bitscoid/bits-bang-motion.git ~/.config/opencode/skills/bits-bang-motion
```

### Claude Code

Plugin marketplace:

```
/plugin marketplace add bitscoid/bits-bang-motion
/plugin install bits-bang-motion@bits-bang-motion
```

Manual install (same layout):

```bash
git clone https://github.com/bitscoid/bits-bang-motion.git ~/.claude/skills/bits-bang-motion
```

### Codex CLI

```bash
git clone https://github.com/bitscoid/bits-bang-motion.git ~/.codex/skills/bits-bang-motion
```

If your Codex setup uses a custom skills folder, clone there instead; you can also reference `SKILL.md` from `AGENTS.md`.

### Gemini CLI, Cursor and other agents

Clone (or copy) this folder into the skills directory your agent reads, or into the project, and reference `SKILL.md` from `GEMINI.md`, `.cursor/rules` or your system prompt.

### Update from GitHub

```bash
# Git-based installs (opencode, Claude Code manual, Codex, other agents)
git -C ~/.config/opencode/skills/bits-bang-motion pull --ff-only
```

Claude Code plugin: run `/plugin marketplace update bits-bang-motion` (then `/plugin install bits-bang-motion@bits-bang-motion` if prompted). Re-run the toolchain check after updating.

Upstream attribution reference (only for diffing the fork, not for install):

```bash
git clone https://github.com/bangtutorial/bang-motion /tmp/bang-motion-upstream
```

This repository keeps the original as a second remote named `upstream`, so `git fetch upstream` works and `git diff upstream/main` shows exactly what this fork changes.

> Install **one copy** only. Two copies with the same skill name (for example a plugin and a manual folder) conflict, and the plugin wins.

The skill triggers on requests like "make a kinetic typography video…", "explainer…", or a complaint that a web animation "looks like PowerPoint".

### Shared rules dependency

This skill points to the shared BITS rules in the `bits-video-produksi` skill (`references/aturan-bersama.md` §1–14, `references/pembagian-aturan.md`, `references/gaya-explainers.md`). Install that skill alongside this one so those references resolve.

## Requirements

| To… | You need |
|---|---|
| **Watch** the result | a browser + internet (GSAP and Three.js load from vendored files or CDN). Nothing else. |
| Verify frames automatically | Node + puppeteer (`scripts/snap.mjs`, `qc/sync_gate.py`, `qc/geometry_gate.py`; Chrome via `BITS_BROWSER`) — optional; `?debug=1` works by hand |
| Type gate | Python 3 (`qc/type_gate.py`) — required before render |
| Three.js gate | Python 3 (`qc/three_gate.py`) — required; every film renders a real Three.js scene |
| Export MP4 | Node + puppeteer + ffmpeg (`scripts/export-frames.mjs`) — optional |
| Generate a voice-over | `GEMINI_API_KEY` (`scripts/tts-gemini.py`) — optional |
| Generate a music bed | numpy only (`scripts/make_music.py`) — optional |
| Generate images | `IMG_API_KEY` + `IMG_BASE_URL` for the relay (`scripts/image-gen.py`) — optional; without a relay only Pollinations runs |
| Write publish copy | ffmpeg/ffprobe to measure the file — the upload package is part of the deliverable |
| Word-level sync | faster-whisper + ffmpeg (`scripts/asr-words.py`) — optional |
| Sync to voice-over | word-level via faster-whisper, **or** per-pause with no extra install: `scripts/vo-pauses.html` |
| Use video clips | MP4 (H.264) or WebM files in `assets/` — optional |
| Build in After Effects | After Effects + the Higgsfield MCP bridge — optional |

A deliverable never needs `npm install` to be watched.

## How the rules work

- **Style brief before code** — concept, structure fingerprint, palette with sources, display font, background surface and motion, render family, transitions, one special moment.
- **Direction from the topic, not a template** — the visual direction is composed per film from eight axes (`aturan-bersama.md` §14); there are no starters and no fixed style menu.
- **Examples are principles, not scripts** — every mechanism is derived from the topic; the example's colors, shapes and layout never carry over.
- **Living typography** — sentence case, emphasis by order, size, or pause; word highlights and punctuation only when they add meaning.
- **A background that never sits still** — a chosen background motion, and color changes with a visible trigger.
- **Video as footage layers** — clips follow the timeline clock, so scrubbing and MP4 export stay frame-accurate.
- **A camera that works** — breathing drift, motivated push-throughs, and in UI demos a camera that follows the important clicks.
- **Structural anti-slide checks** — no fading sections, a persistent subject or world, at most two text levels, varied transitions with real depth.
- **Readable on phones** — no text under 38 px on a 1080-wide stage (body ≥ 44, label ≥ 38, credit ≥ 38).

Full detail lives in `SKILL.md` and `references/`.

## Repository layout

```
SKILL.md                         rules & workflow (read by the agent)
.claude-plugin/                  plugin + marketplace manifests
references/
  anti-ppt.md                    slide patterns → fixes
  techniques.md                  typography, camera, transitions, backgrounds, render families
  kurva-gerak.md                 craft: curves per role, velocity continuity, carrier contract, review flags
  PREMIUM-3D.md                  premium 3D recipe: PBR, studio lighting, post, camera, checklist
  explainer.md                   visual direction, camera recipes, VO re-timing
  voiceover.md                   script → TTS → word timing → cues → music → MP4 with audio
  imagegen.md                    image models, fallback chain, prompt discipline
  publish.md                     the upload package: shape, caption rules per platform
  kartun-panggung.md             cartoon stage direction
  architecture.md                stage, camera rig, determinism, export
  ae-bridge-higgsfield.md        building inside After Effects via the MCP bridge
  roadmap.md                     where the skill is heading
scripts/
  snap.mjs                       verify: capture key seconds
  export-frames.mjs              export: frame-by-frame PNG → MP4
  tts-gemini.py                  script.txt → audio/voiceover.wav (Gemini TTS)
  asr-words.py                   audio → audio/words.json (faster-whisper)
  make-cues.mjs                  words.json → audio/cues.js for the page
  make_music.py                  synthesised music bed from a chord progression
  image-gen.py                   text → PNG through a measured model chain
  vo-pauses.html                 voice-over pause detection, no ffmpeg needed
  serve.py                       no-cache dev server (optional)
  chip-centring.py               verify two-axis centring of text inside chips
  kepala-ekspresi.py             generated head → happy/worried/shocked + blink variants
  ae/bridge/                     After Effects bridge helpers
qc/                              checks that read a file, the page, not the timeline
  type_gate.py                   preset chosen, resolvable, capRatio valid
  three_gate.py                  fails until a real Three.js scene is rendered
  cues_gate.py                   audio/cues.js: word order, no overlap, tail = CUES.dur
  sync_gate.py                   rendered page: keyword visible at its word, not before (needs cases)
  geometry_gate.py               rendered page: safe box, rail, read line, cap height, collisions
  safe_band.py                   the portrait/landscape content box cannot drift
  cek.py                         black + frozen frames and loudness from the finished MP4
  sync-cases.json                one {text, t_vo} per keyword; ships empty, fill per film
docs/gallery/                    README preview images
```

## FAQ

<details>
<summary><b>Is the output a video file?</b></summary>

The deliverable is an `index.html` that plays like a video: autoplay, loop, no player chrome. When you need a file, `scripts/export-frames.mjs` renders it frame by frame to MP4.
</details>

<details>
<summary><b>Will every video end up looking the same?</b></summary>

That is the main thing the skill prevents. The palette and shapes come from your brand, the structure comes from a concept chosen for your product, and each project must differ from the previous one in both skin and structure.
</details>

<details>
<summary><b>Can I give it a reference video?</b></summary>

Yes. The agent takes rhythm, energy, and motion language from it — not the palette, fonts, layout, scene order, or signature moments.
</details>

<details>
<summary><b>Do I need photos?</b></summary>

Only for photo-based styles. Use your own, a licensed stock set, or let the agent generate fictional people and props through an image MCP. Otherwise pick an illustrated or typographic style.
</details>

<details>
<summary><b>Can I use video clips?</b></summary>

Yes. Clips become footage layers: trimmed, masked, graded, and animated with the rest of the scene, always in sync with the timeline — including frame-by-frame MP4 export. Use your own footage, licensed stock, or clips generated through a video MCP.
</details>

<details>
<summary><b>Can it build in After Effects?</b></summary>

Yes, for cartoon explainers: with After Effects open and the Higgsfield MCP bridge connected, the agent builds compositions, characters, and keyframes directly in AE.
</details>

## Contributing

Issues and pull requests are welcome. When you add a rule, describe which failure it prevents and offer it as a menu option rather than a single "right answer". Bump `version` in `SKILL.md` and the plugin manifests, and add a line to `CHANGELOG.md`.

## License

[MIT](LICENSE) © 2026 [BITS](https://github.com/bitscoid/bits-bang-motion), derived from [Bang Motion](https://github.com/bangtutorial/bang-motion) © 2026 Bang Tutorial. See [NOTICE](NOTICE) for the attribution record.
