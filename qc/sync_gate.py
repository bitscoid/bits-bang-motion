#!/usr/bin/env python3
"""
The sync gate for BITS Bang Motion (GSAP timeline in one HTML file) — the
bang equivalent of Remotion's `qc/sync-gate.mjs` and HyperFrames'
`qc/make_sync_probe.py` + `qc/sync_gate.py`.

Drives the built page in a headless browser, `seek()`s to `t - 0.15` and
`t + 0.10` around each keyword's spoken word, and proves the text is visible
late and invisible early. Same asymmetry everywhere: 0.1 s late is invisible,
appearing early is a visible defect.

    python3 qc/sync_gate.py --cases '[{"text":"ngantuk","t_vo":0.55}]'
    python3 qc/sync_gate.py --cases-file qc/sync-cases.json
    python3 qc/sync_gate.py --report            # findings never fail

Cases: `{"text", "t_vo"}` — `t_vo` is seconds into the **voiceover**. The gate
adds `vo_delay` once (`audio/cues.js` `window.CUES.voDelay`, or
`audio/words.json` `vo_delay`); never bake it into the case. Shipped state:
NO cases -> the gate refuses (exit 2) rather than report a green run that
checked nothing.

Seeking: the page exposes `window.OPENER.seek(t)` (bang starter rig) with a
true frame-accurate seek (two rAF waits — `force`/`updateToRoot` flags
on). Without it the gate fails with the recipe to add the five-line seek.
Playback must be paused/clean: pass `?clean=1&ratio=9x16|16x9` (same query
`scripts/export-frames.mjs` uses), so autoplay cannot race the probe.

Visibility: a text counts only when the rendered state shows it — computed
opacity of the element and every ancestor > 0.05, `visibility`/`display` not
hidden, and a non-empty box. Element trees are read leaf-first so one line
made of per-word spans reports its whole visible string.

Matching: normalized (whitespace + case), substring both ways — a case can be
a word inside a drawn sentence or a sentence containing the word. ASR
spelling is kept as-is in the cases; type what the page actually draws.

Requires: python3 + Node with `puppeteer` or `puppeteer-core` resolvable from
the project (`npm install --no-save puppeteer-core`), and a Chrome the Node
side can find (bang ships no browser of its own).
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

NODE_SCRIPT = r"""
const fs = require('node:fs');
const {execSync} = require('node:child_process');
const path = require('node:path');

const req = JSON.parse(fs.readFileSync(0, 'utf8'));
// req: {page, cases:[{text, at}], W, H, browser?}

function findPuppeteer() {
  // walk up from cwd and from the page: projects nest, node_modules may sit
  // two levels up; then the global npm root; then npx caches, where a
  // one-off `npx puppeteer-core` run leaves an install behind.
  const up = (dir) => {
    const out = [];
    let cur = dir;
    for (let i = 0; i < 4 && cur; i++) {
      out.push(cur);
      cur = path.dirname(cur);
    }
    return out;
  };
  const bases = [...up(process.cwd()), ...up(path.dirname(req.page))];
  try { bases.push(execSync('npm root -g', {encoding: 'utf8'}).trim()); } catch (e) {}
  const extras = [
    path.join(process.env.HOME ?? '', '.npm', '_npx'),
  ];
  for (const dir of extras) {
    if (!fs.existsSync(dir)) continue;
    for (const e of fs.readdirSync(dir, {withFileTypes: true})) {
      if (e.isDirectory()) bases.push(path.join(dir, e.name, 'node_modules'));
    }
  }
  for (const base of [...new Set(bases)]) {
    for (const mod of ['puppeteer', 'puppeteer-core']) {
      try { return require(require.resolve(mod, {paths: [base]})); } catch (e) {}
    }
  }
  return null;
}

function findChrome() {
  if (process.env.BITS_BROWSER) return process.env.BITS_BROWSER;
  if (req.browser) return req.browser;
  // chrome-headless-shell layouts used by the other BITS engines, then PATH
  const home = process.env.HOME ?? process.env.USERPROFILE ?? '';
  const candidates = [
    '.cache/remotion/chrome-headless-shell/linux64/chrome-headless-shell-linux64/chrome-headless-shell',
    '.cache/hyperframes/chrome', // directory: probed below
  ].map((rel) => path.join(home, rel));
  for (const c of candidates) {
    if (!fs.existsSync(c)) continue;
    const st = fs.statSync(c);
    if (st.isDirectory()) {
      const stack = [c];
      while (stack.length) {
        const dir = stack.pop();
        for (const e of fs.readdirSync(dir, {withFileTypes: true})) {
          const p = path.join(dir, e.name);
          if (e.isDirectory()) stack.push(p);
          else if (e.name === 'chrome-headless-shell' && fs.statSync(p).size > 1e6) return p;
        }
      }
    } else if (st.size > 1e6) return c;
  }
  for (const name of ['google-chrome', 'chromium', 'chromium-browser', 'chrome']) {
    try { return execSync('command -v ' + name, {encoding: 'utf8'}).trim(); } catch (e) {}
  }
  return null;
}

const puppeteer = findPuppeteer();
if (!puppeteer) {
  console.error(JSON.stringify({error: 'no puppeteer: npm install --no-save puppeteer-core'}));
  process.exit(2);
}
const exe = findChrome();
if (!exe) {
  console.error(JSON.stringify({error: 'no Chrome. Set BITS_BROWSER=/path/to/chrome'}));
  process.exit(2);
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: exe,
    args: ['--no-sandbox', '--disable-gpu', '--allow-file-access-from-files'],
    headless: 'new',
  });
  try {
    const page = await browser.newPage();
    await page.setViewport({width: req.W, height: req.H});
    page.on('pageerror', (e) => console.error('pageerror: ' + e.message));
    await page.goto(req.page, {waitUntil: 'networkidle0', timeout: 45000});

    const seekInfo = await page.evaluate(async () => {
      // local seek: GSAP globals only (a page without the OPENER rig)
      const tl = () => {
        const list = [];
        if (window.__timelines) for (const k of Object.keys(window.__timelines)) list.push(window.__timelines[k]);
        if (window.timeline) list.push(window.timeline);
        return list;
      };
      const hasOpener = typeof window.OPENER?.seek === 'function';
      const hasTl = tl().length > 0;
      if (!hasOpener && !hasTl) return {ok: false, why: 'no window.OPENER.seek and no registered timeline'};
      // a page still in its font-load / autoplay path can fight the probe;
      // real bang rigs expose OPENER.ready — wait for it when present.
      if (window.OPENER && window.OPENER.ready === false) {
        const t0 = Date.now();
        while (window.OPENER.ready === false && Date.now() - t0 < 20000) {
          await new Promise((r) => setTimeout(r, 120));
        }
      }
      const seek = async (t) => {
        if (hasOpener) {
          await window.OPENER.seek(t);
          await window.OPENER.seek(t);
          await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
          return;
        }
        for (const x of tl()) x.pause(x.totalDuration() ? Math.min(t, x.totalDuration()) : 0);
        await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
      };
      await seek(0);
      return {ok: true, via: hasOpener ? 'OPENER.seek' : 'gsap-timelines',
              total: hasOpener ? (window.OPENER.dur ?? window.OPENER.DURATION ?? null)
                               : Math.max(...tl().map((x) => x.totalDuration() || 0))};
    });
    if (!seekInfo.ok) {
      console.error(JSON.stringify({error: seekInfo.why}));
      process.exit(2);
    }

    // One JS pass that seeks and reports per-word leaf visibility.
    // Defined once so every sample measures with identical logic.
    // (__qcSeek is installed first, just below.)
    await page.evaluate(() => {
      const tl = () => {
        const list = [];
        if (window.__timelines) for (const k of Object.keys(window.__timelines)) list.push(window.__timelines[k]);
        if (window.timeline) list.push(window.timeline);
        return list;
      };
      if (typeof window.OPENER?.seek === 'function') {
        // the flip-tag pattern reprints the facing face inside render(); one
        // seek settles GSAP but not that reprint — seek twice like
        // scripts/snap.mjs does, then one rAF for the render tick.
        window.__qcSeek = async (t) => {
          await window.OPENER.seek(t);
          await window.OPENER.seek(t);
          await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
        };
      } else {
        window.__qcSeek = async (t) => {
          for (const x of tl()) x.pause(x.totalDuration() ? Math.min(t, x.totalDuration()) : 0);
          await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
        };
      }
    });
    const textsAt = (t) => page.evaluate(async (seconds) => {
      const seek = window.__qcSeek;
      await seek(seconds);
      const out = [];
      const els = document.querySelectorAll('h1,h2,h3,h4,p,span,div,li,td,figcaption');
      for (const el of els) {
        // leaf-first: an element with element children is represented by them
        if (el.querySelector('h1,h2,h3,h4,p,span,div,li,td,figcaption')) continue;
        let opacity = 1, node = el, hidden = false, quarters = 0;
        while (node && node !== document.documentElement) {
          const cs = getComputedStyle(node);
          opacity *= parseFloat(cs.opacity || '1');
          if (cs.visibility === 'hidden' || cs.display === 'none') { hidden = true; break; }
          // A card face turned past 90° of Y-rotation occupies its box while
          // showing its BACK (backface-visibility:hidden) — the viewer reads
          // the sibling face. getComputedStyle hides the accumulated rotation
          // (the flip tween eases back to a flat matrix), so read the live
          // GSAP rotationY on each element and track the quarter-turns.
          if (window.gsap) {
            const ry = Number(gsap.getProperty(node, 'rotationY')) || 0;
            quarters += Math.round(ry / 180);
          }
          node = node.parentElement;
        }
        if (hidden || quarters % 2 !== 0 || opacity <= 0.05) continue;
        const r = el.getBoundingClientRect();
        if (r.width <= 0 || r.height <= 0) continue;
        const text = (el.textContent || '').replace(/\s+/g, ' ').trim();
        if (text) out.push(text);
      }
      return out;
    }, t);

    const results = [];
    for (const c of req.cases) {
      const late = await textsAt(c.at + 0.10);
      const early = await textsAt(c.at - 0.15);
      const norm = (s) => s.replace(/\s+/g, ' ').trim().toLowerCase();
      const n = norm(c.text);
      const hit = (arr) => arr.some((s) => { const m = norm(s); return m.includes(n) || n.includes(m); });
      results.push({text: c.text, at: c.at, lateVisible: hit(late), earlyVisible: hit(early)});
    }
    console.log(JSON.stringify({ok: true, via: seekInfo.via, results}));
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(JSON.stringify({error: String(e && e.message || e)})); process.exit(2); });
"""


def fail(msg, code=1):
    print(msg, file=sys.stderr)
    sys.exit(code)


def norm(s):
    return re.sub(r"\s+", " ", s).strip().casefold()


def find_cues_vo_delay(project: Path, page: Path | None = None):
    """vo_delay from audio/cues.js (window.CUES) or audio/words.json.

    Falls back to `window.CUES` inside the page itself — a one-file build
    keeps everything in index.html and has no audio/ folder yet.
    """
    cues = project / "audio" / "cues.js"
    if cues.exists():
        txt = cues.read_text(errors="replace")
        m = re.search(r"voDelay['\"]?\s*[:=]\s*([0-9.]+)", txt)
        if m:
            return float(m.group(1)), "audio/cues.js"
    words = project / "audio" / "words.json"
    if words.exists():
        try:
            data = json.loads(words.read_text())
            if isinstance(data.get("vo_delay"), (int, float)):
                return float(data["vo_delay"]), "audio/words.json"
        except Exception:
            pass
    if page is not None and page.exists():
        txt = page.read_text(errors="replace")
        m = re.search(r"voDelay['\"]?\s*[:=]\s*([0-9.]+)", txt)
        if m:
            return float(m.group(1)), f"window.CUES in {page.name}"
    return None, None


def main():
    ap = argparse.ArgumentParser(description="bang-motion sync gate")
    ap.add_argument(
        "--page", default=None, help="index.html (default <root>/index.html)"
    )
    ap.add_argument("--root", default=None, help="project folder (default: cwd)")
    ap.add_argument("--ratio", default=None, choices=("9x16", "16x9"))
    ap.add_argument("--cases", default=None, help="inline JSON: [{text, t_vo}]")
    ap.add_argument("--cases-file", default=None, help="default qc/sync-cases.json")
    ap.add_argument("--report", action="store_true", help="findings never fail")
    ap.add_argument("--keep-node-log", action="store_true")
    a = ap.parse_args()

    root = Path(a.root).resolve() if a.root else Path.cwd().resolve()
    page = Path(a.page) if a.page else root / "index.html"
    if not page.exists():
        fail(f"missing {page}")

    cases = None
    if a.cases:
        try:
            cases = json.loads(a.cases)
        except Exception as e:
            fail(f"--cases is not valid JSON: {e}")
    else:
        cf = Path(a.cases_file) if a.cases_file else root / "qc" / "sync-cases.json"
        if cf.exists():
            try:
                cases = json.loads(cf.read_text())
            except Exception as e:
                fail(f"{cf} is not valid JSON: {e}")
    if not cases:
        fail(
            'sync gate checked nothing: no cases. Pass --cases \'[{"text":..., "t_vo":...}]\''
            " or fill qc/sync-cases.json (one entry per keyword the page draws).",
            2,
        )
    bad = [
        c
        for c in cases
        if not isinstance(c, dict) or "text" not in c or "t_vo" not in c
    ]
    if bad:
        fail(f"cases need text + t_vo: {bad[:3]}")

    vo_delay, source = find_cues_vo_delay(root, page)
    if vo_delay is None:
        fail(
            "no vo_delay found: audio/cues.js (window.CUES.voDelay) or audio/words.json"
        )
    if vo_delay < 0 or vo_delay > 30:
        fail(f"suspicious vo_delay {vo_delay} from {source}")

    query = f"clean=1{('&ratio=' + a.ratio) if a.ratio else ''}"
    page_url = f"file://{page}?{query}"

    req = {
        "page": page_url,
        "W": 1080,
        "H": 1920 if (a.ratio or "9x16") == "9x16" else 1080,
        "cases": [
            {"text": c["text"], "at": vo_delay + float(c["t_vo"])} for c in cases
        ],
        "browser": os.environ.get("BITS_BROWSER"),
    }

    tmp = Path(tempfile.gettempdir()) / f"bang_sync_gate_{os.getpid()}.js"
    tmp.write_text(NODE_SCRIPT)
    try:
        proc = subprocess.run(
            ["node", str(tmp)],
            input=json.dumps(req),
            capture_output=True,
            text=True,
            cwd=str(root),
            timeout=300,
        )
    finally:
        if a.keep_node_log:
            print("node stderr:", proc.stderr[-2000:], file=sys.stderr)
        else:
            tmp.unlink(missing_ok=True)

    if proc.returncode != 0:
        # surface the Node-side error JSON verbatim
        fail(
            f"probe failed: {proc.stderr.strip()[:1500] or proc.stdout.strip()[:500]}",
            2,
        )

    try:
        out = json.loads(proc.stdout.strip().splitlines()[-1])
    except Exception:
        fail(f"could not parse probe output: {proc.stdout[:500]}", 2)

    findings = []
    for r in out["results"]:
        t = r["at"]
        if not r["lateVisible"]:
            findings.append(
                f'missing or late: "{r["text"]}" @ video {t:.2f}s '
                f"(t_vo {t - vo_delay:.2f} + vo_delay {vo_delay:.2f})"
            )
        if r["earlyVisible"]:
            findings.append(f'appears too early: "{r["text"]}" @ video {t:.2f}s')

    head = f"sync gate: {len(cases)} cases, vo_delay {vo_delay:.2f}s ({source}), seek via {out['via']}"
    print(head)
    if findings:
        print("\n".join(findings))
        if not a.report:
            sys.exit(1)
        print("(--report: findings printed, exit 0)")
    else:
        print("sync gate OK")


if __name__ == "__main__":
    main()
