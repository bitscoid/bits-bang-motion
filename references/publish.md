# Publish copy — `output/publish.txt`

You write the upload package. No generator and no validator:
This copy is prose, and good prose is born when the writer is really watching
the video.

**Write this file on EVERY delivery.** It's the last thing the user touches
before posting; without this file he would have to write his own caption after
watching, even though it was work that should have been completed.

## Read the finished video first, then write

Before a line is written, watch what will be sent: Exported MP4, no
the plan. Every claim in the copy must have been stated or shown in
videos. The hook isn't a promise you hope the video keeps.

## What must be measured, not guessed

Don't make up numbers — read from the file:

```bash
ffprobe -v error -show_entries \
  stream=codec_name,width,height,r_frame_rate,channels:format=duration,size \
  -of default=nw=1 output/<slug>.mp4

ffmpeg -hide_banner -i output/<slug>.mp4 \
  -af loudnorm=print_format=summary -f null - 2>&1 | \
  grep -E "Input Integrated|Input True Peak"
```

The `publish.txt` header uses this 7 line header (English key, Indonesian value)
so the files can be sorted and parsed:

```
# PROYEK : <slug>
# VIDEO  : <slug>/output/<slug>.mp4
# CHANNEL: BITS Living   ← SATU kanal produksi; header multi-kanal tidak pernah jadi draft
# DURASI : <detik, satu desimal>
# JUDUL  : <judul post TikTok, maks 90 karakter, tanpa tanda kutip>
# STATUS : PERLU-REVIEW   ← enum sah: SIAP | PERLU-REVIEW | BELUM-ADA-VIDEO; hanya "SIAP" persis + penanda "disetujui CEO" di # UPDATE yang masuk Buffer. Worker menulis PERLU-REVIEW; definisi normatif: workflow BITS alur-video-end-to-end.md §2
# UPDATE : <YYYY-MM-DD> (<apa yang berubah>)
```

The measured spec numbers (fps, number of frames, LUFS, true peak, MB size) are entered
`CATATAN` block, not header. The header with the duration of the essay is a skeleton,
not delivery.

## Full form publish.txt (BITS, 2026-11-21)

This is the only form that applies. There are no other caption rules.

```
# (header 7 baris — persis contoh di atas: # PROYEK s/d # UPDATE)

=== TikTok
<description 30–45 kata, satu paragraf>

<5–8 hashtag>

=== Instagram Reels
<description>

<5–8 hashtag>

=== YouTube Shorts
Judul: <judul maks 100 karakter>
<description>

<5–8 hashtag termasuk #Shorts>

=== YouTube (hanya build 16:9)
Judul: <judul maks 100 karakter>
<deskripsi 2–3 baris pendek>

<5–8 hashtag>

=== CATATAN
- <VO, musik, LUFS, sumber — blok internal, tidak pernah dibaca Buffer>
```

In the platform block there is only a description, one line of hashtags, and — specifically
YouTube block — line `Judul:`. There are no other lines. Block `=== YouTube`
**only** for 16:9 builds; build 9:16 is always three blocks, no matter how long
the video (orientation read from MP4, not from `# DURASI`).

### Description is not a script

The script reaches the audience via voice channels. The caption is read by people who are reading it
decide whether to watch or not, and be read by search engines. Copying the VO line
to caption throws away those two functions at once.

Each description has three moves:

1. **Hook** — a relatable problem or event, not the opening sentence of the VO.
   Must survive truncation of the first ~90 characters.
2. **Value** — what the audience gets after watching, written in words
   what people are really looking for ("how to store rice", "detergent dosage").
3. **Anchor** — call what's in the video ("here's the check order").

30–45 words, one paragraph, no emoji, no em dash.

### Hashtags

One line, 5–8 tags: 2–3 big topics, 2–3 specific, 1 channel tag
(`#bitsstyle` / `#bitscoid` / `#bitsliving`), added block-specific `#Shorts`
YouTube. Call out the subject, not the emotion.

### Banned on platform blocks

- Any CTA: "Contact us", "link in bio", "follow for part 2".
- Line `Video dibuat dengan bantuan AI.` — disclosure is no longer used in
  caption or in frame.
- `Musik: ...` line or any music attribution.
- Numbers, percentages, years, or counts that do not exist in `script.txt`.
- Emoji wall, "viral" words, essay statistics.

### File rules

- No markdown headings inside blocks, no wrapping quotes,
  there are no placeholders left.
- The line `===` is only a marker for humans; the text in between is pasted.
- Landscape build adds `=== YouTube` blocks with `Judul` and `Deskripsi`
  (2–3 short lines, plus a disclaimer if the topic is financial, medical, or
  law). Portrait builds never get that block — explain why in
  `CATATAN`, don't write blocks for formats that aren't video.
- **Do not overwrite existing `publish.txt` without reading it.** That
  the only file that may have been hand edited.
- **Don't write the file before the video is finished.** Without the file there is nothing
  can be measured, so the header will contain essay numbers.
- **Do not send skeletons.** If the copy is not ready, tell me frankly and
  send without claim `publish.txt` complete — file contains "complete caption
  before upload" is a broken promise, not a draft.

## Numbers not in the video = defects, not taste

One thing here is really wrong, not just different: **numbers in the copy
never spoken video.** Caption claims "87 percent of children are addicted
screen" for a video that doesn't call it not a stylistic choice — that's a false claim
attached to the user's face.

Check every number, percentage, year, and count copied against
`script.txt` before writing the file. If it's not there, delete it or insert it
Let's go to the video first.

## Spread to scheduled Buffer posts

Post captions that are already in Buffer do not change when the file is repaired.
Run:

```bash
python3 scripts/buffer-caption-bersih.py   # dari akar repo BITS; dry-run, tampilkan diff
python3 scripts/buffer-caption-bersih.py --apply  # dari akar repo BITS; editPost id + text
```

Assets and `dueAt` are untouched; just `text`.

## Why is there no caption writer script

Tried it. Generator that measures files and validates captions ever
written then deleted: he rejected the caption with 7 tags which actually, according to
user's own judgment, the best copy in that project. Compliance is not quality,
and scripts can't differentiate good hooks from rule-compliant hooks.

The only part that the author cannot check in his own work is
composition number, and it is caught by rereading `script.txt` — step
in the rules above, not the program.