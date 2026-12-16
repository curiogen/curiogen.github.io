#!/usr/bin/env python3
"""Generate CurioGen's illustrative SVG artwork.

Usage:
    python3 scripts/generate_illustrations.py

Writes:
    assets/illustrations/phyllotaxis.svg           home page hero
    assets/img/projects/network-geometry.svg       illustrative project thumbnail

Standard library only. Output is deterministic (fixed seeds), so re-running the
script produces identical files. These images are illustrations of mathematical
models, not research results.
"""
import cmath
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEAL, TEAL_DEEP, YELLOW, RIM = "#00b796", "#007a65", "#ffd33c", "#d9d5c9"


def fmt(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


# --------------------------------------------------------------------------
# Hero: Fibonacci phyllotaxis (golden-angle spiral, as in a sunflower head)
# --------------------------------------------------------------------------
def phyllotaxis(n=420, size=600):
    golden = math.pi * (3 - math.sqrt(5))  # ~137.508 degrees
    c, S = size / 2, size / 2 - 14
    pts = []
    for i in range(1, n + 1):
        r = math.sqrt(i / n)
        t = i * golden
        pts.append((c + S * r * math.cos(t), c - S * r * math.sin(t), r))

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
        'role="img" aria-label="Illustration: a golden-angle phyllotaxis spiral, '
        'the arrangement of seeds in a sunflower head">',
        f'<circle cx="{c}" cy="{c}" r="{S + 8}" fill="none" stroke="{RIM}" stroke-width="1"/>',
    ]
    # parastichies: consecutive Fibonacci neighbours trace the visible spirals
    for step, colour, opacity in ((21, TEAL_DEEP, 0.30), (34, TEAL, 0.38)):
        out.append(f'<g fill="none" stroke="{colour}" stroke-opacity="{opacity}" stroke-width="0.9">')
        for i in range(len(pts) - step):
            (x1, y1, _), (x2, y2, _) = pts[i], pts[i + step]
            out.append(f'<path d="M{fmt(x1)},{fmt(y1)}L{fmt(x2)},{fmt(y2)}"/>')
        out.append("</g>")
    # one highlighted spiral arm (a single 34-parastichy) in golden yellow
    arm = [p for i, p in enumerate(pts, start=1) if i % 34 == 7]
    out.append(f'<path d="M' + "L".join(f"{fmt(x)},{fmt(y)}" for x, y, _ in arm)
               + f'" fill="none" stroke="{YELLOW}" stroke-width="2" stroke-linejoin="round"/>')
    for i, (x, y, r) in enumerate(pts, start=1):
        rad = 1.4 + 3.2 * r
        fill = YELLOW if i % 34 == 7 else (TEAL if i % 3 else TEAL_DEEP)
        out.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(rad)}" fill="{fill}"/>')
    out.append("</svg>")
    return "\n".join(out)


# --------------------------------------------------------------------------
# Project thumbnail: hyperbolic random graph, native disk representation
# --------------------------------------------------------------------------
def hyperbolic_random_graph(n=110, R=9.0, alpha=0.85, seed=7, size=400):
    rnd = random.Random(seed)
    pts = []
    for _ in range(n):
        u = rnd.random()
        r = math.acosh(1 + (math.cosh(alpha * R) - 1) * u) / alpha
        pts.append((r, rnd.uniform(0, 2 * math.pi)))
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            (r1, t1), (r2, t2) = pts[i], pts[j]
            dt = math.pi - abs(math.pi - abs(t1 - t2))
            x = math.cosh(r1) * math.cosh(r2) - math.sinh(r1) * math.sinh(r2) * math.cos(dt)
            if math.acosh(max(1.0, x)) < R:
                edges.append((i, j))
    deg = [0] * n
    for i, j in edges:
        deg[i] += 1
        deg[j] += 1

    poinc = [cmath.rect(math.tanh(r / 2), t) for r, t in pts]

    def native(z):
        rho = min(abs(z), 0.999999999)
        return cmath.rect(2 * math.atanh(rho) / R, cmath.phase(z)) if rho > 1e-12 else 0j

    def geodesic(p, q, k=10):
        w = (q - p) / (1 - p.conjugate() * q)  # Mobius map sending p to 0
        return [((w * s / k) + p) / (1 + p.conjugate() * (w * s / k)) for s in range(k + 1)]

    c, S = size / 2, size / 2 - 10
    xy = lambda z: f"{fmt(c + S * z.real)},{fmt(c - S * z.imag)}"
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
        'role="img" aria-label="Illustration: a hyperbolic random graph">',
        f'<circle cx="{c}" cy="{c}" r="{S}" fill="none" stroke="{RIM}" stroke-width="1.2"/>',
        f'<g fill="none" stroke="{TEAL_DEEP}" stroke-opacity="0.5" stroke-width="1" stroke-linecap="round">',
    ]
    for i, j in edges:
        out.append('<path d="M' + "L".join(xy(native(z)) for z in geodesic(poinc[i], poinc[j])) + '"/>')
    out.append("</g>")
    hubs = set(sorted(range(n), key=lambda i: -deg[i])[:4])
    for i, (r, t) in enumerate(pts):
        z = cmath.rect(r / R, t)
        out.append(f'<circle cx="{fmt(c + S * z.real)}" cy="{fmt(c - S * z.imag)}" '
                   f'r="{fmt(2 + 0.6 * math.sqrt(deg[i]))}" fill="{YELLOW if i in hubs else TEAL}"/>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    targets = {
        ROOT / "assets/illustrations/phyllotaxis.svg": phyllotaxis(),
        ROOT / "assets/img/projects/network-geometry.svg": hyperbolic_random_graph(),
    }
    for path, svg in targets.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg + "\n")
        print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
