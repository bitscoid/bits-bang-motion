#!/usr/bin/env python3
"""
Asserts the content box the starters must keep their text inside. No browser.

    python3 qc/safe_band.py            # 9:16 1080x1920 (default)
    python3 qc/safe_band.py 16x9       # 16:9 1920x1080

Why this exists: a text block can sit inside its own bounding box and still be
covered by the platform's caption stack or the action rail. The numbers below
are fractions of the frame, so they survive both orientations.

Sources: wrapped-video scene-grammar.md (top 12%, bottom 18%, sides 5%) and
motioner typography.md (top 250 px, bottom 400 px on a 1080-wide frame). Top is
13% to clear the taller of the two.
"""

import sys

RATIOS = {
    "9x16": (1080, 1920),
    "16x9": (1920, 1080),
}

BOX = dict(top=0.13, bottom=0.20, left=0.05, right=0.05, read_bottom=0.28)

# The action rail (like/comment/share/audio) sits down the lower right, and it
# only exists on the vertical product.
RAIL = dict(from_y=0.55, inset_right=0.12)

ratio = (sys.argv[1] if len(sys.argv) > 1 else "9x16").lower()
if ratio not in RATIOS:
    sys.exit(f"unknown ratio {ratio!r}; pick one of {', '.join(RATIOS)}")
W, H = RATIOS[ratio]

x0, x1 = round(W * BOX["left"]), round(W * (1 - BOX["right"]))
y0, y1 = round(H * BOX["top"]), round(H * (1 - BOX["bottom"]))
read_y1 = round(H * (1 - BOX["read_bottom"]))
rail_y = round(H * RAIL["from_y"])
rail_x = round(W * (1 - RAIL["inset_right"]))

EXPECTED = {
    "9x16": dict(
        x0=54, x1=1026, y0=250, y1=1536, read_y1=1382, rail_y=1056, rail_x=950, area=60
    ),
    "16x9": dict(
        x0=96, x1=1824, y0=140, y1=864, read_y1=778, rail_y=594, rail_x=1690, area=60
    ),
}

for k, v in dict(
    x0=x0, x1=x1, y0=y0, y1=y1, read_y1=read_y1, rail_y=rail_y, rail_x=rail_x
).items():
    assert v == EXPECTED[ratio][k], f"{k} drifted: {v} != {EXPECTED[ratio][k]}"

# Symmetric sides: the horizontal centre is the frame centre.
assert (x0 + x1) / 2 == W / 2
# The vertical centre sits high, because the platforms stack UI at the bottom.
assert (y0 + y1) / 2 <= H / 2
assert BOX["bottom"] > BOX["top"]

area = round((x1 - x0) * (y1 - y0) / (W * H) * 100)
assert area == EXPECTED[ratio]["area"], f"area drifted to {area}%"
assert area > 55
assert x1 - x0 > W * 0.85, "the box must span nearly the full width"

if ratio == "9x16":
    assert H / 2 - (y0 + y1) / 2 == 67
    assert BOX["read_bottom"] > BOX["bottom"], (
        "read line must sit above the caption stack"
    )

print(
    f"safe band OK ({ratio} {W}x{H}): x {x0}..{x1}, y {y0}..{y1} "
    f"({x1 - x0}x{y1 - y0}, {area}% of frame); read line {read_y1}; "
    f"rail below y {rail_y} pulls right to x {rail_x}"
)
