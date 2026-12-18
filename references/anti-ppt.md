# Anti-PPT — scene design law

This document is the reason this skill exists: consistent "technically correct" results
it fails if it feels like a PPT presentation.

## Why does the model always fall into the slide pattern

The model is trained to organize INFORMATION: title → explanation → supporting evidence.
That structure is good for documents, and fatal for motion graphics.
The promotional video doesn't explain — it **states**, one punch per shot,
and let the movement + music carry the emotion. If you feel
a scene with "lack of information", that's actually a sign that the scene is correct.

## Violation table → fix

| Violation | Repair |
|---|---|
| Kicker "02 — FEATURES" + 2 line title + 2 line body copy + 4 badge chips, left-right column layout | One sentence ≤ 5 words in the middle-up + one product object up to the middle |
| Three large lines of text contain three claims "WITHOUT …" | Headline 2 words + one visual response chosen from the topic: one feature demoed, words change, objects transform, cards are shuffled, grid tiles… — selected per project |
| Product B's film uses product A's film skin (same palette, glow, nebula, font) because it was copied from another project | Style derived from brand B via style brief: palette from B's logo/icon, another character font, another background language, another movement signature (SKILL.md Law #3) |
| All titles ALL CAPITAL, 800 weight wide font, always centered, entered with the same letter stagger — feels stiff | Sentence case weight 500, emphasis on keywords (optional word highlighting — can also be word for word, size, pause, object next to word), no automatic periods (punctuation only when changing meaning), alternating size/direction/position (techniques.md §1) |
| Every title/claim ends in a period, including two-word phrases — feels stiff and template-like | Default no dot; `?` for a real question, a period only for a deliberate two-short-sentence stylengaja dan konsisten (techniques.md §1 aturan 5) |
| Field of 96 stems of blooming white light behind the title — busy background, no contrasting text | Dark pockets under the text, colored particles on the dark side of the palette and dim, ≤ 40 light elements, bloom only on objects (techniques.md §1b) |
| All films are dark with nebulae/particles, background is never considered per segment | Background of the theme (light gradient, soft color, color block, paper, photo, or dark); Changes are decided per segment in the style brief and occur behind cut/wipe (techniques.md §7b) |
| Each film puts a highlight word (underline/pill) in each sentence, or uses the exact same pill + star as another project | Word highlighting is optional and decided upon in the style brief; if used, one shape per video selected per project, not in every sentence, ornamentation only from brand shapes (techniques.md §1) |
| A product-UI film only displays a still screenshot that is zoomed or panned | UI reassembled from product components, instantiated (cursor, finger, or self-reacting UI), data populates, transitions carried UI (built from the topic's UI) |
| The video is pasted full screen with `autoplay loop`, runs on its own clock, and other animations stop while the clip is playing | Clips are installed via
| Two films for different topics both have a backdrop of bars/pieces of light shooting sideways ("lane" / "range") — the result of the "object passes every second" rule | The background motion is selected from the techniques.md §7c menu (moving gradients, blobs, live grains, light washes, rotating shapes, rising particles, breathing grids…) and is different from previous projects; horizontal flow only for speed/flow themes |
| Transitions: giant flat blocks/squares of color sweeping at an angle across each cut ("strange square squares"), or thin lines sweeping | Techniques.md transition menu §4c: 3D push-through, card rotating from depth, thickness object passing through lens, brand shape mask, light wash; minimum two types, one depth, wipe ≤ 2 |
| Flat background of one color (dark or light) from beginning to end | Background surface ≥ 2 layers from menu §7d: glow horizon, diagonal duotone, mesh blob, spotlight + tint, layered sky, texture — colors from palette |
| The background is still, or the background color never changes even though the segment/energy changes | The setting is always moving (§7c); background color can change when needed as long as there is a visible trigger: object closes lens, UI action, push to color field, field sweep, cut on tap (techniques.md §7b) |
| Copy palettes, fonts, and layouts of user-submitted reference videos | Just take the rhythm and the energy; skin is born from the theme of the product — tell it to the user in one sentence |
| Displays `com.example.app` (package name) in the CTA | scene Deleted. Users don't care; if necessary, just search results row store |
| Text in/out with static camera | Shot size changes to storytelling elements (techniques.md §3b) + choreography of intersecting elements (§4b); camera breath as base layer; push-through only when motivated, ±1 per video |
| “Zoom in-out” is done as the camera breathes a few percent — not visible, the video still feels static | Clear change of shot size: the camera gets closer to an element (medium close-up / close-up) then back to wide when the composition takes up the entire frame; labels on screen layers so they don't get cut off (techniques.md §3b) |
| 4 layers of thick glow on all titles | Pure white title + light drop shadow; glow is saved for OBJECTS (product objects, ornaments) |
| Warp background 520 long white lines | 300 short particles in matching dark colors — the background should not compete with the subject |
| Evenly blue background (flat) | Bold vertical gradation: almost black above, blazing on the lower horizon |
| The UI element (status badge) appears before the main sentence | Order of attention: sentence → main object → supporting details |
| Push-through zoom is used in ALL transitions | Motion library: spin, 3D yaw, roll, elements flying through the lens; zoom only when motivated (e.g. diving into a mockup screen). "One type of transition in all cuts" = PPT transition template, only expensive version |
| Whip-pan translation — the edge of the stage opens into a black gap | It read "move page". Never move the world until the edge is visible |
| Surprise spin/yaw/roll (zoom+spin suddenly with blur in each cut) | That's the PRESET language of video editors, not motion design. Replace: breathing camera + choreography of intersecting elements + object wipe |
| The demo UI felt static: UI full in frame, camera still, only cursor moving, clicks too small to read | The camera follows the interaction if necessary: ​​get close to the area to be clicked (scale 1.4–2.2, 0.6–0.9 s ease in-out), click read, then back/pan to the result; not on every click (techniques.md §8) |
| Different films come out with the same framework: text zooms in then pops out to the left, three feature tiles, typed input box, hook → features → features → promise → logo → CTA — looks like a template even though the colors are new | Three candidate concepts from `film-konsep.md`, one selected from the nature of the product; the fingerprint structure is different from the previous film; canonical components max two and only if required concept |

## Common failure patterns in explainers

Example of a 30 sec, 6 scene history explainer, that feels like a PPT. The code:

| Which is made | Why PPT | Which should be |
|---|---|---|
| 6 × `<section class="scene">` contains full-bleed photos, alternately lit `autoAlpha` | Change section = change slide, regardless of transition | One flowing world; the scene changes because the camera/world moves or whips to another angle |
| Each section: eyebrow (kicker) + 2 line title + credits | Three levels of text = slide layout | One big number/sentence + one label that lives in the world |
| Motion only Ken Burns photo 1.08 → 1.015 and scale bump `#world` 1.12 → .96 in each cut | The same motion in all cut = template | Parallax, passing objects, whip, instruments (map/profile/speedometer), camera breathes differently per moment |
| Light leak in every cut | Video editor presets | Save it for one special moment |
| No subject persists between scenes | There is nothing for the audience to “take” | Hero present > 60 % duration |

Lesson: narrative law alone is not enough; need structural restrictions that can be checked from code
(SKILL.md → “Structural prohibitions”) and a visual direction composed from the topic with no starter template.

## Principles that can be brought to any project

1. **One shot = one statement.** Sentences ≤ 5 words are stronger than
   complete sentence. "Two words. One hit." beat "This app
   can do X, Y, and Z for you."
2. **Attention hierarchy per scene:** sentence first, main object next,
   the very last detail — never reverse.
3. **Long text is a bug.** If a claim requires > 6 words,
   break it into two scenes or turn it into a visual (icons, numbers, mockups).
4. **Metadata is not content.** Package name, long URL, version, footnote —
   throw it away. The lay audience doesn't read it, the technical audience doesn't need it.
5. **UI Mockup is text-heavy excluded** — app screen may be full
   small text because it is read as an IMAGE, not as text. Precisely
   that: the mockup must be faithful to the original application (fonts, colors, layout).
6. **Movement is the sentence too.** Zoom in = emphasis; pan along =
   gradual disclosure; pull-back = reveal; small bounce = playful.
   Choose movements that are meaningful to the sentence, not random.
7. **Motion designer style transitions, not editor presets.** Two failures
   general: translational whip uncovers edge ("moves page"); spin/yaw shock
   read the editor's preset effects. The truth:
   (a) BREATHE camera — slow zoom drift without stopping, never
   jerking; (b) displacement is carried out CHOREOGRAPHY OF ELEMENTS that come out
   enter over time; (c) OBJECT WIPE — a sweeping element/ornament
   as the lens closes the frame, the scene changes behind it; (d) fast zoom
   only when MOTIVATED (dive into the mockup screen). Any shock effect
   (sudden zoom/rotate + blur in each cut) is a danger sign.
8. **The camera is the unifier.** Once you have a camera rig that drives
   all over the world, separate scenes feel like one film. Without it,
no matter how many polishes per scene, the result is still an autoplay deck.
9. **Asymmetrical in-out rhythm.** Slow-firm entry (0.7–1.3 seconds,
   `power4.out`), fast exit (0.35–0.55 seconds, `power2.in`). Symmetrical
   feels mechanical.
10. **Choose 1–2 special moments.** Most expensive effects (3D pan per word, logo
   build-on) only used once or twice. Used everywhere,
   stopped feeling special.
11. **When in doubt, darken the background and make the text bigger.** Contrast is
    the cheapest production that is most often forgotten.

## Flavor calibration (fast heuristic)

Screenshot a frame then ask:

- Can this frame be a corporate slide without being changed? → fail, overhaul.
- Do my eyes know where to look in 0.2 seconds? → otherwise,
  subtract elements.
- If all the text were hidden, would the background still be interesting but not
  noisy? → both must be yes.
- Is something MOVING because of the camera, not because of the elements
  animate itself? → must be yes at every transition.
