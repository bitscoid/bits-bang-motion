#!/usr/bin/env python3
"""CI smoke test for bits-bang-motion: layout/audit checks, compile, gate fixtures."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


def run(cmd, cwd=None, expect=0):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    check(r.returncode == expect, f"{' '.join(map(str, cmd))} (cwd {cwd}) -> {r.returncode}, expected {expect}\n{r.stdout[-500:]}\n{r.stderr[-500:]}")
    return r


skill = (ROOT / "SKILL.md").read_text()
check(re.search(r"^name:\s*bits-bang-motion\s*$", skill, re.M), "frontmatter name")
check(re.search(r"^description:", skill, re.M), "frontmatter description")
m = re.search(r'^  version:\s*"([^"]+)"', skill, re.M)
ver = m.group(1) if m else ""
check(bool(ver), "SKILL metadata version")
docs = "\n".join(p.read_text() for p in ROOT.rglob("*.md") if ".git" not in p.parts and p.name != "CHANGELOG.md")
for sec in ("§9", "§10", "§11", "§12", "§13", "§14"):
    check(re.search(r"aturan-bersama\.md`?\s*" + sec, docs), f"missing shared pointer {sec}")
check("pembagian-aturan.md" in docs, "missing pembagian-aturan pointer")
check("kinetic typography" in docs.lower() and "default" in docs.lower(), "kinetic typography default missing")
check(not (ROOT / "assets").exists(), "starters/assets directory should be removed")
check(not (ROOT / "references" / "opener-konsep.md").exists(), "opener-konsep.md should be removed")
for stale in ("starter-explainer", "starter-opener", "opener-konsep.md"):
    check(stale not in docs, f"stale reference present: {stale}")
for p in ROOT.rglob("*"):
    if not p.is_file() or ".git" in p.parts or p.suffix not in (".md", ".py", ".mjs", ".js", ".json"):
        continue
    if p.name == "smoke.py" or p.parent.name == ".github":
        continue
    t = p.read_text(errors="ignore")
    for bad in ("/root/", "/Users/", "/tmp/opencode"):
        check(bad not in t, f"absolute path {bad} in {p.relative_to(ROOT)}")

for f in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
    p = ROOT / f
    check(p.exists(), f"missing {f}")
    if p.exists():
        d = json.loads(p.read_text())
        v = d.get("version") or (d.get("plugins", [{}])[0].get("version") if d.get("plugins") else None)
        check(v == ver, f"{f} version {v} != SKILL version {ver}")
check((ROOT / "CHANGELOG.md").exists() and f"## {ver}" in (ROOT / "CHANGELOG.md").read_text(), "CHANGELOG missing version heading")
check(f"version-{ver}-" in (ROOT / "README.md").read_text(), "README version badge")

for p in list((ROOT / "qc").glob("*.py")) + list((ROOT / "scripts").glob("*.py")):
    run([sys.executable, "-m", "py_compile", str(p)])
for p in (ROOT / "scripts").glob("*.mjs"):
    run(["node", "--check", str(p)])

with tempfile.TemporaryDirectory() as td:
    d = Path(td)
    for sub in ("qc", "assets/fonts", "work"):
        (d / sub).mkdir(parents=True)
    shutil.copy2(ROOT / "qc" / "type-presets.json", d / "qc")
    shutil.copy2(ROOT / "qc" / "type_gate.py", d / "qc")
    shutil.copy2(ROOT / "qc" / "three_gate.py", d / "qc")
    for f in ("Quicksand", "Nunito", "PatrickHand"):
        (d / "assets" / "fonts" / f"{f}.ttf").write_bytes(b"x" * 2048)
    idx = d / "index.html"
    idx.write_text("<!doctype html><html><head><style>\n"
                   "@font-face { font-family: 'Quicksand'; src: url('assets/fonts/Quicksand.ttf'); }\n"
                   "@font-face { font-family: 'Nunito'; src: url('assets/fonts/Nunito.ttf'); }\n"
                   "@font-face { font-family: 'Patrick Hand'; src: url('assets/fonts/PatrickHand.ttf'); }\n"
                   "</style><script>window.BITS_TYPE_PRESET = 'playful-bold';</script></head><body></body></html>")
    run([sys.executable, "qc/type_gate.py"], cwd=d)
    run([sys.executable, "qc/three_gate.py"], cwd=d, expect=1)
    idx.write_text(idx.read_text().replace("</body>", '<script src="three.min.js"></script><script>const r = new THREE.WebGLRenderer(); const s = new THREE.Scene();</script>\n</body>'))
    run([sys.executable, "qc/three_gate.py"], cwd=d)
    idx.write_text(idx.read_text().replace("playful-bold", ""))
    run([sys.executable, "qc/type_gate.py"], cwd=d, expect=1)

if FAIL:
    print("FAIL:")
    for f in FAIL:
        print(" -", f)
    sys.exit(1)
print("bits-bang-motion smoke OK")
