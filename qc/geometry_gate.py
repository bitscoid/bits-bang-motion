#!/usr/bin/env python3
"""
The geometry gate for BITS Bang Motion (GSAP timeline in one HTML file) —
the bang counterpart of Remotion's `qc/geometry-gate.mjs` and the motion
engine's `qc/geometry_gate.py`. Same numbers everywhere:

  edge 4%          both orientations, every element that carries meaning
  portrait box     top 13% / bottom 20% / 5% both sides; on 1080x1920 that is
                   x 54..1026, y 250..1536; decorative paint may bleed
  action rail      below 55% of the height the right edge pulls in to 88%
  read line        anything that must be read sits above 28% from the bottom
  title-safe 10%   landscape readable text (no portrait band, no feed UI)
  cap height       primary 4% / supporting 2.5% of the SHORT side; measured
                   per face from the canvas, never assumed 0.72
  collision        coverage of the smaller box > 2% flags; identical boxes
                   are a deliberate re-draw (a word over its own highlight)

Normative copy: `bits-video-produksi: references/aturan-bersama.md` §11;
`qc/safe_band.py` proves the constants themselves have not drifted.

    python3 qc/geometry_gate.py                       # default 9 samples
    python3 qc/geometry_gate.py --samples 15
    python3 qc/geometry_gate.py --report              # findings never fail
    python3 qc/geometry_gate.py --deco "grain,watermark"

How it reads: the same leaf-first pass as the sync gate — every leaf text
element, computed opacity through ancestors > 0.05, non-empty box — plus
`getBoundingClientRect` and the *measured* cap height. Cap height is measured
per face on a canvas with `TextMetrics.actualBoundingBoxAscent` for "H";
a face that fails to load reports `cap measure failed` once (a face that
never resolves is the type gate's finding, repeated per sample here).

Roles: no `data-qc` in this engine. Everything counts as content;
`--deco <strings>` marks text that may bleed past the portrait box (a grain
label, a watermark) while still keeping the 4% edge. Sentences drawn as
per-word `.w` spans are merged back into one line box before the checks, so
one sentence is one subject — not twelve colliding words.

Requires the same Node setup as `qc/sync_gate.py` (puppeteer or
puppeteer-core + a Chrome; `BITS_BROWSER` overrides the path).
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

NODE_SCRIPT = r"""
const fs = require('node:fs');
const {execSync} = require('node:child_process');
const path = require('node:path');

const req = JSON.parse(fs.readFileSync(0, 'utf8'));
// req: {page, W, H, samples, deco:[strings], duration?}

function findPuppeteer() {
  const up = (dir) => {
    const out = [];
    let cur = dir;
    for (let i = 0; i < 4 && cur; i++) { out.push(cur); cur = path.dirname(cur); }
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
  const home = process.env.HOME ?? process.env.USERPROFILE ?? '';
  const candidates = [
    '.cache/remotion/chrome-headless-shell/linux64/chrome-headless-shell-linux64/chrome-headless-shell',
    '.cache/hyperframes/chrome',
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
    await page.goto(req.page, {waitUntil: 'networkidle0', timeout: 45000});
    await page.evaluate(() => {
      const tl = () => {
        const list = [];
        if (window.__timelines) for (const k of Object.keys(window.__timelines)) list.push(window.__timelines[k]);
        if (window.timeline) list.push(window.timeline);
        return list;
      };
      if (typeof window.OPENER?.seek === 'function') {
        window.__qcSeek = (t) => window.OPENER.seek(t);
      } else {
        window.__qcSeek = async (t) => {
          for (const x of tl()) x.pause(x.totalDuration() ? Math.min(t, x.totalDuration()) : 0);
          await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
        };
      }
    });
    if (req.duration) {
      await page.waitForFunction(
        (ms) => window.OPENER?.ready === true || window.__qcReady === true,
        {timeout: ms, polling: 200},
        20000,
      );
    }

    const boxesAt = (t) => page.evaluate(async (seconds) => {
      await window.__qcSeek(seconds);
      const LEAF = 'h1,h2,h3,h4,p,span,div,li,td,figcaption';
      const stageEl = document.getElementById('stage') || document.body;
      // stage geometry, NOT the window: a camera-move world is bigger than the
      // frame and its off-screen parts are not visible content. Rects are
      // translated into stage coordinates so the safe bands compare against
      // what the viewer actually sees.
      const sr = stageEl.getBoundingClientRect();
      const raw = [];
      let csFont = null; // weight of the last measured label, set below
      document.querySelectorAll(LEAF).forEach((el) => {
        if (el.querySelector(LEAF)) return;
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
        if (hidden || quarters % 2 !== 0 || opacity <= 0.05) return;
        const r = el.getBoundingClientRect();
        // stage coordinates; drop anything entirely outside the frame
        const x = r.x - sr.x, y = r.y - sr.y;
        if (x + r.width <= 0 || y + r.height <= 0 || x >= sr.width || y >= sr.height) return;
        const text = (el.textContent || '').replace(/\s+/g, ' ').trim();
        if (!text) return;
        const cs = getComputedStyle(el);
        raw.push({
          text,
          x, y, w: r.width, h: r.height,
          fontSize: parseFloat(cs.fontSize),
          weight: cs.fontWeight,
          family: cs.fontFamily.split(',')[0].replace(/["']/g, '').trim(),
          inSvg: !!el.querySelector('svg'),
          capPx: null,
        });
      });
      // measure cap height once per face+weight with the canvas
      const caps = {};
      for (const b of raw) {
        const k = b.family + '@' + b.weight;
        if (caps[k] !== undefined) { b.capPx = caps[k]; continue; }
        try {
          const c = document.createElement('canvas');
          const ctx = c.getContext('2d');
          // font-weight matters: JetBrains Mono 700 caps at 25px/34px, the
          // plain face reports 22 — measure with the weight actually used.
          ctx.font = `${b.weight} ${b.fontSize}px ${b.family}`; // no quotes: a quoted fallback list silently measures the fallback (22 vs 25)
          const m = ctx.measureText('H');
          caps[k] = m.actualBoundingBoxAscent > 0 ? m.actualBoundingBoxAscent : null;
        } catch (e) { caps[k] = null; }
        b.capPx = caps[k];
      }
        // per-word spans (`.sent .w`) merge greedily by baseline + gap, but a
        // WRAPPED line must not merge with the next one: two 68 px lines at a
        // 77 px pitch overlap vertically and would read as one tall box. Cap
        // the merge to glyphs of near-equal size (a 16 px SVG label must not
        // swallow a 34 px tag) and a gap under 1.6 em.
        raw.sort((a, b2) => a.y - b2.y || a.x - b2.x);
        const lines = [];
        for (const b of raw) {
          const last = lines[lines.length - 1];
          if (last) {
            const oy = Math.min(last.y + last.h, b.y + b.h) - Math.max(last.y, b.y);
            const sameLine =
              oy > 0.6 * Math.min(last.h, b.h) &&
              b.h < 1.45 * last.h && last.h < 1.45 * b.h;
            const gap = Math.max(b.x - (last.x + last.w), last.x - (b.x + b.w));
            // a word gap is a fraction of the glyph height; kerning may go a
            // little negative, but a large negative gap means two stacked
            // plates crossing — different subjects, never one line
            const minH = Math.min(last.h, b.h);
            if (sameLine && gap >= -0.25 * minH && gap <= 0.55 * minH) {
              const x1 = Math.max(last.x + last.w, b.x + b.w);
              const y1 = Math.max(last.y + last.h, b.y + b.h);
              last.x = Math.min(last.x, b.x); last.y = Math.min(last.y, b.y);
              last.w = x1 - last.x; last.h = y1 - last.y;
              last.text += ' ' + b.text;
              last.fontSize = Math.max(last.fontSize, b.fontSize);
              if (b.capPx && (!last.capPx || b.capPx > last.capPx)) last.capPx = b.capPx;
              continue;
            }
          }
          lines.push({...b});
        }
      // clip to the frame: an element half-out of frame is a defect on the
      // visible part, but the check must measure the visible band, so clamp
      for (const b of lines) {
        const cx0 = Math.max(0, b.x), cy0 = Math.max(0, b.y);
        const cx1 = Math.min(sr.width, b.x + b.w), cy1 = Math.min(sr.height, b.y + b.h);
        b.cx = cx0; b.cy = cy0; b.cw = cx1 - cx0; b.ch = cy1 - cy0;
      }
      return lines.filter((b) => b.cw > 0 && b.ch > 0);
    }, t);

    const total = req.duration ?? (await page.evaluate(() =>
      window.OPENER?.DURATION ?? window.OPENER?.dur ??
      (window.__timelines ? Math.max(...Object.values(window.__timelines).map((x) => x.totalDuration() || 0)) : 0)
    ));
    if (!total) { console.error(JSON.stringify({error: 'duration unknown (OPENER.DURATION or a registered timeline)'})); process.exit(2); }

    const findings = [];
    const SAFE = {edge: 0.04, portrait: {top: .13, bottom: .20, left: .05, right: .05, readBottom: .28},
                  rail: {fromY: .55, insetRight: .12}, readEdge: 0.10};
    const EPS = 0.5;
    const W = req.W, H = req.H;
    const PORTRAIT = H > W;
    const short = Math.min(W, H);
    const P = SAFE.portrait;
    const box = {x0: Math.round(W * P.left), x1: Math.round(W * (1 - P.right)),
                 y0: Math.round(H * P.top), y1: Math.round(H * (1 - P.bottom)),
                 readY1: Math.round(H * (1 - P.readBottom)),
                 railY: Math.round(H * SAFE.rail.fromY),
                 railX1: Math.round(W * (1 - SAFE.rail.insetRight))};
    const deco = (req.deco || []).map((s) => s.toLowerCase());
    const isDeco = (text) => deco.some((d) => text.toLowerCase().includes(d));
    const capFailures = new Set();

    for (let i = 1; i <= req.samples; i++) {
      const t = (i / (req.samples + 1)) * total;
      const lines = await boxesAt(t);
      for (const b of lines) {
        const x0 = b.cx, y0 = b.cy, x1 = b.cx + b.cw, y1 = b.cy + b.ch;
        const label = b.text.length > 42 ? b.text.slice(0, 42) + '…' : b.text;
        // clipped = the box ran past the frame: that IS a safe-area defect
        const clipped = b.cw < b.w - 1 || b.ch < b.h - 1;
        if (clipped ||
            x0 < W * SAFE.edge || x1 > W * (1 - SAFE.edge) ||
            y0 < H * SAFE.edge || y1 > H * (1 - SAFE.edge)) {
          findings.push(`t=${t.toFixed(1)}s safe-area: "${label}" box ${Math.round(b.x)},${Math.round(b.y)} ${Math.round(b.w)}x${Math.round(b.h)}${clipped ? ' (terpotong frame)' : ''}`);
        }
        if (isDeco(label)) continue;
        if (PORTRAIT) {
          const over = [];
          if (y0 < box.y0 - EPS) over.push(`top 13% (y ${box.y0})`);
          if (y1 > box.y1 + EPS) over.push(`bottom 20% (y ${box.y1})`);
          if (x0 < box.x0 - EPS) over.push(`left 5% (x ${box.x0})`);
          if (x1 > box.x1 + EPS) over.push(`right 5% (x ${box.x1})`);
          if (over.length) findings.push(`t=${t.toFixed(1)}s safe-box: "${label}" crosses ${over.join(', ')} of the portrait box`);
          if (y1 > box.railY && x1 > box.railX1 + EPS) {
            findings.push(`t=${t.toFixed(1)}s action-rail: "${label}" right edge ${Math.round(x1)} passes x ${box.railX1} below y ${box.railY} (like/comment/share sit there)`);
          }
          if (y1 > box.readY1 + EPS && b.h <= 0.06 * H) {
            findings.push(`t=${t.toFixed(1)}s read-band: "${label}" bottom ${Math.round(y1)} is below the 28% read line (${box.readY1})`);
          }
        } else if (y0 < H * SAFE.readEdge || y1 > H * (1 - SAFE.readEdge) ||
                   x0 < W * SAFE.readEdge || x1 > W * (1 - SAFE.readEdge)) {
          findings.push(`t=${t.toFixed(1)}s title-safe: "${label}" is outside the ${Math.round(SAFE.readEdge * 100)}% title-safe box`);
        }
        if (b.capPx && !b.inSvg) {
          const need = b.fontSize >= 1.6 * short * 0.04 / 0.72 ? 0.04 : 0.025;
          // hairline labels are metadata (a plate tag, a caption rule), not
          // reading text — the read-band check already guards sentences.
          if (b.capPx < short * need && b.fontSize >= short * 0.02) {
            findings.push(`t=${t.toFixed(1)}s cap-height: "${label}" cap ${b.capPx.toFixed(0)}px < ${(short * need).toFixed(0)}px (${(need * 100).toFixed(1)}% of ${short})`);
          }
        } else if (!capFailures.has(b.family)) {
          capFailures.add(b.family);
          findings.push(`t=${t.toFixed(1)}s cap measure failed for "${b.family}" — face may not have loaded (check @font-face + file)`);
        }
      }
      for (let a = 0; a < lines.length; a++) {
        for (let c = a + 1; c < lines.length; c++) {
          const A = lines[a], B = lines[c];
          const ix = Math.max(0, Math.min(A.x + A.w, B.x + B.w) - Math.max(A.x, B.x));
          const iy = Math.max(0, Math.min(A.y + A.h, B.y + B.h) - Math.max(A.y, B.y));
          if (ix * iy <= 0) continue;
          const smaller = Math.min(A.w * A.h, B.w * B.h);
          if (smaller <= 0) continue;
          const cover = (ix * iy) / smaller;
          if (cover > 0.02) {
            findings.push(`t=${t.toFixed(1)}s collision: "${A.text.slice(0, 30)}" / "${B.text.slice(0, 30)}" cover ${(cover * 100).toFixed(0)}%`);
          }
        }
      }
    }
    console.log(JSON.stringify({ok: true, total, findings}));
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(JSON.stringify({error: String(e && e.message || e)})); process.exit(2); });
"""


def main():
    ap = argparse.ArgumentParser(description="bang-motion geometry gate")
    ap.add_argument(
        "--page", default=None, help="index.html (default <root>/index.html)"
    )
    ap.add_argument("--root", default=None, help="project folder (default: cwd)")
    ap.add_argument("--ratio", default="9x16", choices=("9x16", "16x9"))
    ap.add_argument(
        "--samples", type=int, default=None, help="sample frames (default 9)"
    )
    ap.add_argument("--report", action="store_true", help="findings never fail")
    ap.add_argument(
        "--deco",
        default=os.environ.get("BITS_DECO", ""),
        help="comma-separated strings that may bleed past the portrait box",
    )
    a = ap.parse_args()

    root = Path(a.root).resolve() if a.root else Path.cwd().resolve()
    page = Path(a.page) if a.page else root / "index.html"
    if not page.exists():
        print(f"missing {page}", file=sys.stderr)
        sys.exit(1)

    W, H = (1080, 1920) if a.ratio == "9x16" else (1920, 1080)
    req = {
        "page": f"file://{page}?clean=1{f'&ratio={a.ratio}' if a.ratio != '9x16' else ''}",
        "W": W,
        "H": H,
        "samples": a.samples or int(os.environ.get("QC_SAMPLES", 9)),
        "deco": [s.strip() for s in a.deco.split(",") if s.strip()],
    }

    tmp = Path(tempfile.gettempdir()) / f"bang_geometry_gate_{os.getpid()}.js"
    tmp.write_text(NODE_SCRIPT)
    try:
        proc = subprocess.run(
            ["node", str(tmp)],
            input=json.dumps(req),
            capture_output=True,
            text=True,
            cwd=str(root),
            timeout=600,
        )
    finally:
        tmp.unlink(missing_ok=True)

    if proc.returncode != 0:
        print(
            f"probe failed: {proc.stderr.strip()[:1500] or proc.stdout.strip()[:500]}",
            file=sys.stderr,
        )
        sys.exit(2)

    try:
        out = json.loads(proc.stdout.strip().splitlines()[-1])
    except Exception:
        print(f"could not parse probe output: {proc.stdout[:500]}", file=sys.stderr)
        sys.exit(2)

    PORTRAIT = H > W
    P = {"top": 0.13, "bottom": 0.20, "left": 0.05, "right": 0.05}
    head = (
        f"geometry gate: {req['samples']} samples, {W}x{H} "
        f"({'portrait' if PORTRAIT else 'landscape'}), edge 0.04, "
        + (
            f"portrait box x {round(W * P['left'])}..{round(W * (1 - P['right']))} "
            f"y {round(H * P['top'])}..{round(H * (1 - P['bottom']))}, read line {round(H * 0.72)}, "
            f"rail x {round(W * 0.88)} below y {round(H * 0.55)}"
            if PORTRAIT
            else "no portrait band (landscape), title-safe 0.10"
        )
    )
    print(head)
    if out["findings"]:
        print("\n".join(dict.fromkeys(out["findings"])))
        if not a.report:
            sys.exit(1)
        print("(--report: findings printed, exit 0)")
    else:
        print("geometry gate OK")


if __name__ == "__main__":
    main()
