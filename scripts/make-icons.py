#!/usr/bin/env python3
"""Generate Pocket Snake app icons (SVG sources + PNGs via rsvg-convert).

Run from the repo root:  python3 scripts/make-icons.py
"""
import os
import subprocess

NAVY_TOP, NAVY, NAVY_DARK = "#3a4a74", "#26324c", "#141b30"
LCD, LCD_EDGE, INK, DIM = "#aab887", "#8f9c6e", "#263219", "#9eac7c"

# 9 x 7 pixel art: S-shaped snake whose head (H) is about to eat the food (F)
ART = [
    ".#####H.F",
    ".#.......",
    ".######..",
    "......#..",
    ".######..",
    ".#.......",
    ".#.......",
]


def lcd_art(x0, y0, size):
    """Return SVG for an LCD screen of side `size` at (x0, y0)."""
    cols, rows = 9, 7
    pad = size * 0.08
    cell = (size - 2 * pad) / cols
    gy = y0 + (size - rows * cell) / 2
    gx = x0 + pad
    gap = cell * 0.09
    out = [
        f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" rx="{size*0.07:.1f}" fill="{LCD}"/>',
        f'<rect x="{x0+3}" y="{y0+3}" width="{size-6}" height="{size-6}" rx="{size*0.06:.1f}" fill="none" stroke="{LCD_EDGE}" stroke-width="6"/>',
    ]
    for r, line in enumerate(ART):
        for c, ch in enumerate(line):
            x, y = gx + c * cell, gy + r * cell
            if ch == ".":
                out.append(f'<rect x="{x+gap:.1f}" y="{y+gap:.1f}" width="{cell-2*gap:.1f}" height="{cell-2*gap:.1f}" fill="{DIM}"/>')
            elif ch in "#H":
                out.append(f'<rect x="{x+gap:.1f}" y="{y+gap:.1f}" width="{cell-2*gap:.1f}" height="{cell-2*gap:.1f}" fill="{INK}"/>')
                if ch == "H":  # eye, looking right toward the food
                    e = cell * 0.26
                    out.append(f'<rect x="{x+cell*0.56:.1f}" y="{y+cell*0.25:.1f}" width="{e:.1f}" height="{e:.1f}" fill="{LCD}"/>')
            elif ch == "F":  # pixel diamond
                u = (cell * 1.1) / 5
                for j, row in enumerate(["00100", "01110", "11111", "01110", "00100"]):
                    for i, b in enumerate(row):
                        if b == "1":
                            out.append(f'<rect x="{x-cell*0.05+i*u:.1f}" y="{y-cell*0.05+j*u:.1f}" width="{u+.3:.1f}" height="{u+.3:.1f}" fill="{INK}"/>')
    return "\n  ".join(out)


def icon_svg(maskable):
    defs = f'''<defs>
    <linearGradient id="shell" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{NAVY_TOP}"/><stop offset=".45" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY_DARK}"/>
    </linearGradient>
  </defs>'''
    if maskable:  # full bleed; artwork kept inside the 80% safe circle
        bg = '<rect width="512" height="512" fill="url(#shell)"/>'
        bezel, screen = (100, 312), (118, 276)
    else:
        bg = ('<rect x="16" y="16" width="480" height="480" rx="108" fill="url(#shell)"/>'
              '<rect x="16" y="16" width="480" height="480" rx="108" fill="none" stroke="#5a6c98" stroke-opacity=".6" stroke-width="4"/>')
        bezel, screen = (62, 388), (84, 344)
    bz = f'<rect x="{bezel[0]}" y="{bezel[0]}" width="{bezel[1]}" height="{bezel[1]}" rx="{bezel[1]*0.11:.0f}" fill="#0f1424"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" shape-rendering="crispEdges">
  {defs}
  {bg}
  {bz}
  {lcd_art(screen[0], screen[0], screen[1])}
</svg>
'''


def main():
    os.makedirs("icons", exist_ok=True)
    for name, mask in (("icon", False), ("maskable", True)):
        with open(f"icons/{name}.svg", "w") as f:
            f.write(icon_svg(mask))
    jobs = [("icon", 192, "icon-192.png"), ("icon", 512, "icon-512.png"),
            ("maskable", 192, "maskable-192.png"), ("maskable", 512, "maskable-512.png"),
            ("maskable", 180, "apple-touch-icon.png"), ("icon", 32, "favicon-32.png")]
    for src, size, out in jobs:
        subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size),
                        f"icons/{src}.svg", "-o", f"icons/{out}"], check=True)
    print("icons written")


if __name__ == "__main__":
    main()
