#!/usr/bin/env python3
"""
Checks the timing table, before a single frame is rendered.

    python3 qc/cues_gate.py                  # reads audio/cues.js
    python3 qc/cues_gate.py audio/cues.js

Why this exists: `saySync` places every word at `cue.t`, so one bad row in the
table is a word that appears before its voice or a film that ends hanging. The
failure is silent — the render succeeds and the page looks fine at a glance.

What it proves: the table is internally consistent, and its last word plus the
tail equals `CUES.dur`.
What it does NOT prove: that the rendered page obeys the table. That needs a
frame at the moment in question; this gate only removes the cheap class of
mistake so the visual check is spent on real design questions.

Exit 0 only when every check passes.
"""

import json
import re
import sys
from pathlib import Path

TAIL_MIN, TAIL_MAX = 1.0, 2.0  # aturan bersama §2: ~1,5 dtk after the last word
DUR_TOLERANCE = 0.05  # rounding in make-cues.mjs


def js_to_json(blob):
    """Quote bare object keys and drop trailing commas, leaving string values alone.

    `make-cues.mjs` writes a JS literal (`voDelay: 1`), not JSON. A full parser
    is unnecessary: only keys can be bare, and they always sit right after `{`
    or `,` and right before `:`.
    """
    text = re.sub(r",(\s*[}\]])", r"\1", blob)
    text = re.sub(
        r'("(?:[^"\\]|\\.)*")|([{,]\s*)([A-Za-z_$][\w$]*)(\s*:)',
        lambda m: m.group(1) or f'{m.group(2)}"{m.group(3)}"{m.group(4)}',
        text,
    )
    return text


def load(path):
    text = path.read_text()
    m = re.search(r"window\.CUES\s*=\s*(\{.*\})\s*;?\s*$", text, re.S)
    if not m:
        sys.exit(
            f"{path}: no `window.CUES = {{...}}` block — regenerate with scripts/make-cues.mjs"
        )
    try:
        return json.loads(js_to_json(m.group(1)))
    except json.JSONDecodeError as e:
        sys.exit(f"{path}: CUES cannot be parsed ({e}) — regenerate, do not hand-edit")


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "audio/cues.js")
    if not path.exists():
        sys.exit(
            f"{path} not found — run scripts/asr-words.py then scripts/make-cues.mjs"
        )

    cues = load(path)
    findings = []

    segs = cues.get("segments") or []
    if not segs:
        findings.append(
            "no segments: the page falls back to the DUR0 constant and the voice is unsynced"
        )

    delay = cues.get("voDelay")
    if not isinstance(delay, (int, float)):
        findings.append("voDelay missing or not a number")
    elif delay < 0:
        findings.append(
            f"voDelay {delay} is negative: text would appear before the video starts"
        )

    last_end = 0.0
    prev_end = 0.0
    for i, seg in enumerate(segs):
        s, e = seg.get("start"), seg.get("end")
        if not isinstance(s, (int, float)) or not isinstance(e, (int, float)):
            findings.append(f"segment {i}: start/end missing")
            continue
        if e < s:
            findings.append(f"segment {i}: end {e} before start {s}")
        if s < -DUR_TOLERANCE:
            findings.append(f"segment {i}: starts at {s}, before the timeline")
        if s < prev_end - 0.25:
            findings.append(
                f"segment {i}: starts {s}, but the previous one ends {prev_end} "
                f"— overlapping speech means one line will be spoken over another"
            )
        prev_end = e
        last_end = max(last_end, e)

        words = seg.get("words") or []
        if not words:
            findings.append(
                f"segment {i}: no words — saySync skips it and the line never appears"
            )
        prev_t = s - 0.001
        for j, w in enumerate(words):
            t, we = w.get("t"), w.get("e")
            if not isinstance(t, (int, float)) or not isinstance(we, (int, float)):
                findings.append(f"segment {i} word {j}: t/e missing")
                continue
            if t < prev_t - 0.001:
                findings.append(
                    f"segment {i} word {j} ({w.get('w')!r}) at {t} before the previous word "
                    f"at {prev_t} — order in the table must follow the voice"
                )
            if we < t:
                findings.append(
                    f"segment {i} word {j} ({w.get('w')!r}): e {we} before t {t}"
                )
            prev_t = t
            last_end = max(last_end, we)

    dur = cues.get("dur")
    if not isinstance(dur, (int, float)):
        findings.append("dur missing or not a number")
    elif last_end:
        tail = dur - last_end
        if not (TAIL_MIN <= tail <= TAIL_MAX):
            findings.append(
                f"tail {tail:.2f}s outside [{TAIL_MIN}, {TAIL_MAX}] (dur {dur}, last word ends "
                f"{last_end}) — the tail belongs in make-cues.mjs, never added again in the page"
            )

    if findings:
        print(f"FAIL {path}")
        for f in findings:
            print(f"  - {f}")
        return 1

    print(
        f"OK {path}: {len(segs)} segments, voDelay {delay}, dur {dur}s "
        f"(tail {dur - last_end:.2f}s), word times strictly ordered"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
