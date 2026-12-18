# Roadmap — where this skill is heading

This skill is deliberately **not a template library**. It ships rules and architecture;
the visual direction is composed per film from the topic.

Priorities:

1. **Creative direction freedom.** Keep the eight axes and example catalogue
   (`bits-video-produksi: references/gaya-explainers.md`) fresh, with new examples
   from accepted projects — never convert them into a fixed style menu or starter.
2. **Three.js craft.** Every film renders at least one real Three.js scene
   (`qc/three_gate.py`); evolve scene techniques and performance guidance.
3. **Type preset parity.** Eight registers and `capRatio` data stay identical across
   the four BITS skills; `qc/type_gate.py` enforces a real choice.
4. **Gate parity.** `qc/sync_gate.py`, `qc/geometry_gate.py`, `qc/type_gate.py`,
   `qc/three_gate.py`, `qc/safe_band.py`, `qc/cek.py`, `qc/sync-cases.json` match the
   contract of the other three skills.
5. **Shared support scripts.** TTS, ASR, image generation, music, chip centring,
   VO pause detection and related scripts stay in sync with the other skills.
6. **Never lock to one library or one look.** GSAP + Three.js are the base; choose
   additional tools when the topic needs them, and keep motion deterministic.
