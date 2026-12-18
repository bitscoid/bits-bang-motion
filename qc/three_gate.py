#!/usr/bin/env python3
"""
The Three.js gate for BITS Bang Motion — every BITS browser-engine film must
actually render at least one Three.js scene.

    python3 qc/three_gate.py            # exits 1 on a finding
    python3 qc/three_gate.py --report   # print findings, exit 0
    python3 qc/three_gate.py --root <project>

Fails on:
  1. no Three.js reference in index.html or local .js files (module import,
     require, CDN/vendor script)
  2. no real THREE usage with a renderer/scene (`THREE.WebGLRenderer`,
     `THREE.Scene`, `THREE.PerspectiveCamera`) — a bare import or a commented
     snippet is not a scene

Comments are stripped before checking, so a commented snippet does not pass.
"""

import re
import sys
from pathlib import Path

REPORT = "--report" in sys.argv
ROOT_ARG = None
if "--root" in sys.argv:
    i = sys.argv.index("--root")
    if i + 1 < len(sys.argv):
        ROOT_ARG = sys.argv[i + 1]


def resolve_root():
    if ROOT_ARG:
        return Path(ROOT_ARG).expanduser().resolve()
    cwd = Path.cwd()
    if (cwd / "index.html").exists():
        return cwd
    here = Path(__file__).resolve().parent.parent
    if (here / "index.html").exists():
        return here
    return cwd


ROOT = resolve_root()
findings = []


def strip_comments(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"^[ \t]*//.*$", "", text, flags=re.M)
    return text


if not (ROOT / "index.html").exists():
    sys.exit(
        f"missing {ROOT / 'index.html'} — run from the project root or pass --root"
    )

paths = (
    [ROOT / "index.html"]
    + [p for p in ROOT.glob("*.js") if p.is_file() and p.name != "index.html"]
    + [
        p
        for p in (ROOT / "js").rglob("*")
        if p.is_file() and p.suffix in (".js", ".mjs", ".ts")
    ]
    if (ROOT / "js").exists()
    else [ROOT / "index.html"] + [p for p in ROOT.glob("*.js") if p.is_file()]
)

texts = [
    (p.relative_to(ROOT), strip_comments(p.read_text(errors="replace"))) for p in paths
]

THREE_REF = re.compile(
    r"""from\s+['"]three['"]|require\(\s*['"]three['"]\s*\)|three(?:\.module)?(?:\.min)?\.js|three@|vendor/three""",
    re.I,
)
THREE_USE = re.compile(r"\bTHREE\.[A-Za-z]")
THREE_SCENE = re.compile(r"\bTHREE\.(WebGLRenderer|Scene|PerspectiveCamera)\b")

if not any(THREE_REF.search(t) for _, t in texts):
    findings.append(
        "no Three.js reference found — load three (module/CDN/vendored) in index.html"
    )
if not any(THREE_USE.search(t) for _, t in texts):
    findings.append(
        "no THREE.* usage found — Three.js must be rendered, not only loaded"
    )
if not any(THREE_SCENE.search(t) for _, t in texts):
    findings.append(
        "no THREE.WebGLRenderer / THREE.Scene / THREE.PerspectiveCamera found — build a real Three.js scene"
    )

if findings:
    print("\n".join(dict.fromkeys(findings)))
    if not REPORT:
        sys.exit(1)
    print("(--report: findings printed, exit 0)")
else:
    print("three gate OK")
