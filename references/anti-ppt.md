# Anti-PPT — common slide patterns and their fixes

This is a working checklist for the "structural restrictions" in `SKILL.md`. Read it
before designing a scene and again before submitting. A scene that matches any row below
is a defect: fix it, or state why the choice is deliberate for this topic.

## The tells

| What the code shows | Why it reads as a slide | Fix |
|---|---|---|
| Three or more `<section>` scenes toggled with `autoAlpha` / opacity | scene change comes from a fade, not from the world or camera | one continuous world; move the camera, whip, push through, or change the world |
| No persistent visual thread; full-bleed photos alternate with no shared space | each beat is an unrelated slide | one subject that persists, or one collage/paper/white world the camera explores |
| Eyebrow/kicker + title + body/credits = 3 text levels | slide title hierarchy | at most two levels: one large number/sentence + one world label |
| Kicker labels (“01 — FEATURES”) or channel/category names drawn in frame | slide template furniture | remove them; the frame contains world content only |
| Ken Burns (1.0 → 1.05) is the only motion | still photo with a slow zoom | give every second a moving background language (`techniques.md` §7c) |
| Fade + scale bump + light leak on every cut | one transition preset applied everywhere | vary transitions by boundary: whip, cut to an instrument, push-through, object wipe |
| Three feature tiles in a row, typed input box, hook → feature → feature → promise → logo → CTA | generic template framework | derive the structure from the topic and the chosen visual direction |
| Text enlarges then exits left as the opening move in every film | repeated template opening | compose an opening from the topic; no starter or fixed opening |
| One sentence + one picture per scene, alternating | slideshow with moving pictures | 3–5 elements entering incrementally per phrase (`explainer.md` "One scene = 3–5 stacked elements") |
| Zoom < 1.08 so the subject is tiny and empty ground fills half the frame | miniature/slide framing | frame-sized stages; zoom 1.08–1.95 on the subject (`kartun-panggung.md` Law 1) |
| All titles ALL CAPS at weight 800, centred, same letter stagger | default title treatment | sentence case weight 500–600, emphasis on keywords, vary position/size/direction |
| Every title ends with a period, including two-word phrases | stiff template punctuation | default no period; `?` for a real question; period only for a deliberate two-sentence style |
| Every beat has a corner label | house-style furniture | labels are optional; vary position or omit |
| Highlight pill + star repeated from another project | borrowed signature | highlight words optional; one shape per film, chosen for this project |
| Sideways bars/lines/streaks through the frame every second | "motion for motion's sake" pattern | background motion from the chosen language; sideways streaks only for a speed/flow theme, never two projects in a row |
| Flat single-colour background | cheapest default | ≥ 2 layers (base + light/texture/blob), palette colours, always moving |
| Text over a background as bright as the letters | unreadable and generic | luminance under text ≤ 25% or ≥ 80%; dim pockets; grayscale test |
| Same palette/font/background as the previous film | template repetition | at least three of palette, font, background, motion signature, mechanism must differ |
| Film copied from another project's skin or a starter | template | there are no starter files; derive direction from the topic via the eight axes |
| Still screenshot of a product UI, zoomed or panned | fake demo | rebuild the UI from product components; cursor, state changes, live data |
| Kicker/badge/feature chips packed around the title | feature-list slide | one main object; chips only when they belong to the demonstrated product UI |

## Check before submitting

- The scene changes because the world or camera changes, not because an element fades.
- One visual thread persists from start to end.
- At most two text levels per scene; no kickers, step labels or channel names.
- Every second has visible motion from the chosen background language and/or subject.
- Cut transitions vary; no single effect is applied to every boundary.
- Background is layered and moving; colour changes have visible triggers.
- Text readable on a phone; contrast and safe box pass the geometry gate.
- The film differs from the previous project in skin and structure.
- No starter template, no inherited opening/closing, no borrowed highlight shape.

A scene that passes the hard gates but matches these tells still reads as a template.
Fix the cause; do not add decoration on top.
