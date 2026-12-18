#!/usr/bin/env python3
"""
The type gate for BITS Bang Motion — fails until a preset is chosen.

    python3 qc/type_gate.py              # run from the project root
    python3 qc/type_gate.py --root <dir>

The eight registers in qc/type-presets.json are the same data as the other
three BITS skills. Set the chosen key in index.html's <head>:

    window.BITS_TYPE_PRESET = 'editorial';

or for a family the table does not list (still three distinct families):

    window.BITS_TYPE_PRESET = 'custom';
    window.BITS_TYPE_CUSTOM = {display: 'Family A', meta: 'Family B', accent: 'Family C'};

Fails on:
  1. window.BITS_TYPE_PRESET is missing, empty, or not a known key / "custom"
  2. the chosen preset reuses a family across roles
  3. a family cannot be resolved: not declared by an @font-face in index.html
     with its file in assets/fonts/, and not loaded from Google Fonts
  4. a preset entry has no capRatio, a wrong key, or a ratio outside (0, 1)

Warns, never fails, when this folder repeats the previous run's preset.
"""

import argparse
import json
import re
import sys
from pathlib import Path

ap = argparse.ArgumentParser(description="bits-bang-motion type gate")
ap.add_argument("--root", default=None)
a = ap.parse_args()

if a.root:
    ROOT = Path(a.root).expanduser().resolve()
elif (Path.cwd() / "index.html").exists():
    ROOT = Path.cwd()
else:
    ROOT = Path(__file__).resolve().parent.parent

INDEX = ROOT / "index.html"
PRESETS_FILE = ROOT / "qc" / "type-presets.json"
RECORD = ROOT / "work" / "type-used.json"

findings = []
warnings = []

if not INDEX.exists():
    sys.exit(f"missing {INDEX}")
if not PRESETS_FILE.exists():
    sys.exit(
        f"missing {PRESETS_FILE.relative_to(ROOT)} — copy qc/type-presets.json from the skill"
    )

try:
    presets = json.loads(PRESETS_FILE.read_text())
except Exception as e:
    sys.exit(f"qc/type-presets.json is not valid JSON: {e}")

index = INDEX.read_text(errors="replace")

# --- validate the preset data itself -----------------------------------------
for key, p in sorted(presets.items()):
    fams = [p.get("display"), p.get("meta"), p.get("accent")]
    ratios = p.get("capRatio")
    if not isinstance(ratios, dict):
        findings.append(f'preset "{key}" has no capRatio in qc/type-presets.json')
        continue
    for fam in fams:
        if fam not in ratios:
            findings.append(f'preset "{key}" capRatio has no entry for "{fam}"')
    for fam in sorted(set(ratios) - set(fams)):
        findings.append(
            f'preset "{key}" capRatio names "{fam}", not one of its families'
        )
    for fam, val in sorted(ratios.items()):
        if not isinstance(val, (int, float)) or not (0 < val < 1):
            findings.append(
                f'preset "{key}" capRatio for "{fam}" is {val!r}; expected 0 < r < 1'
            )

m = re.search(r"window\.BITS_TYPE_PRESET\s*=\s*['\"]([^'\"]*)['\"]", index)
chosen = m.group(1) if m else ""


def font_declared(fam):
    # @font-face in index.html (same rule as hyperframes)
    for block in re.findall(r"@font-face\s*\{[^}]*\}", index, re.S):
        if re.search(r"font-family\s*:\s*['\"]?" + re.escape(fam) + r"['\"]?", block):
            urls = re.findall(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", block)
            if not urls:
                return False
            for u in urls:
                u = u.split("?")[0].split("#")[0]
                if u.startswith("data:"):
                    continue
                p = (ROOT / u).resolve()
                try:
                    ok = p.is_file() and p.stat().st_size > 0
                except OSError:
                    ok = False
                if not ok:
                    return False
            return True
    # or loaded from Google Fonts in the document
    gf = fam.replace(" ", "+")
    if re.search(r"fonts\.googleapis\.com[^\"']*family=" + re.escape(gf), index, re.I):
        return True
    if re.search(
        r"fonts\.googleapis\.com[^\"']*family=" + re.escape(fam.replace(" ", "%20")),
        index,
        re.I,
    ):
        return True
    return False


if not m:
    findings.append("window.BITS_TYPE_PRESET is not set in index.html.")
elif not chosen:
    findings.append(
        "window.BITS_TYPE_PRESET is empty. Pick the topic's register:\n    "
        + "\n    ".join(sorted(presets) + ["custom"])
    )
elif chosen == "custom":
    mc = re.search(r"window\.BITS_TYPE_CUSTOM\s*=\s*\{([^}]*)\}", index)
    if not mc:
        findings.append(
            'BITS_TYPE_PRESET is "custom" but window.BITS_TYPE_CUSTOM is not set in index.html.\n'
            "    Expected: {display: 'Family', meta: 'Family', accent: 'Family'}"
        )
    else:
        fams = dict(
            re.findall(r"(display|meta|accent)\s*:\s*['\"]([^'\"]+)['\"]", mc.group(1))
        )
        if sorted(fams) != ["accent", "display", "meta"]:
            findings.append(
                "window.BITS_TYPE_CUSTOM must name display, meta and accent."
            )
        elif len(set(fams.values())) < 3:
            findings.append("window.BITS_TYPE_CUSTOM reuses a family across roles.")
        else:
            for role, fam in sorted(fams.items()):
                if not font_declared(fam):
                    findings.append(
                        f'custom {role} family "{fam}" is not declared by an @font-face with its\n'
                        "    file in assets/fonts/ (or a Google Fonts link) — it would render in the fallback."
                    )
elif chosen not in presets:
    findings.append(
        f'window.BITS_TYPE_PRESET "{chosen}" is not a preset, and is not "custom". Valid keys:\n    '
        + "\n    ".join(sorted(presets) + ["custom"])
    )
else:
    p = presets[chosen]
    fams = [p["display"], p["meta"], p["accent"]]
    if len(set(fams)) < 3:
        findings.append(
            f'preset "{chosen}" reuses a family across roles ({", ".join(fams)}).'
        )
    for fam in fams:
        if not font_declared(fam):
            findings.append(
                f'preset "{chosen}" names "{fam}", which is not declared by an @font-face with its\n'
                "    file in assets/fonts/ (or a Google Fonts link) — it would render in the fallback."
            )

previous = None
if RECORD.exists():
    try:
        previous = json.loads(RECORD.read_text()).get("preset")
    except Exception:
        previous = None
if previous and previous == chosen:
    warnings.append(
        f'this folder already ran with "{chosen}". Reruns are fine; a new film in the\n'
        "    same series should pick a different register."
    )

if warnings:
    for w in warnings:
        print(f"note: {w}")
if findings:
    print("\n".join(findings))
    sys.exit(1)

RECORD.parent.mkdir(parents=True, exist_ok=True)
RECORD.write_text(json.dumps({"preset": chosen}, indent=1))
print(f"type gate OK: {chosen}")
