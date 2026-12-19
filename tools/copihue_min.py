"""Minimalist copihue: flat silhouette, coarse triangulation, then conforming longest-edge
bisection (Rivara) refined toward the three tepal tips -> a clearly non-uniform mesh."""
import math, os, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)

RED, RED2, GREEN, INK, PAPER = "#c8102e", "#a00d25", "#2f7d3a", "#1b1d23", "#fffdf8"

def ear_clip(poly):
    idx = list(range(len(poly))); tris = []
    def area(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    sgn = 1 if sum(area(poly[0], poly[i], poly[i+1]) for i in range(1, len(poly)-1)) > 0 else -1
    def inside(p, a, b, c):
        d1, d2, d3 = area(p, a, b), area(p, b, c), area(p, c, a)
        return (d1*sgn > 0) and (d2*sgn > 0) and (d3*sgn > 0)
    while len(idx) > 3:
        for k in range(len(idx)):
            i, j, l = idx[k-1], idx[k], idx[(k+1) % len(idx)]
            a, b, c = poly[i], poly[j], poly[l]
            if area(a, b, c)*sgn <= 0: continue
            if any(inside(poly[m], a, b, c) for m in idx if m not in (i, j, l)): continue
            tris.append((i, j, l)); idx.pop(k); break
    tris.append(tuple(idx)); return tris

def refine(pts, tris, marker, levels):
    pts = [tuple(p) for p in pts]; tris = [tuple(t) for t in tris]
    for _ in range(levels):
        mids = {}
        def mid(i, j):
            k = (min(i, j), max(i, j))
            if k not in mids:
                pts.append(((pts[i][0]+pts[j][0])/2, (pts[i][1]+pts[j][1])/2)); mids[k] = len(pts)-1
            return mids[k]
        def longest(t):
            e = [(t[0], t[1], t[2]), (t[1], t[2], t[0]), (t[2], t[0], t[1])]
            return max(e, key=lambda e: math.dist(pts[e[0]], pts[e[1]]))
        def bisect(t):
            i, j, k = longest(t); m = mid(i, j); return [(i, m, k), (m, j, k)]
        new = []
        for t in tris:
            c = [sum(pts[v][d] for v in t)/3 for d in (0, 1)]
            new += bisect(t) if marker(*c) else [t]
        tris = new
        # closure (Rivara): bisect by longest edge any triangle that has a hanging node
        changed = True
        while changed:
            changed = False; nxt = []
            for t in tris:
                if any((min(a, b), max(a, b)) in mids for a, b in [(t[0], t[1]), (t[1], t[2]), (t[2], t[0])]):
                    nxt += bisect(t); changed = True
                else:
                    nxt.append(t)
            tris = nxt
    return pts, tris

# ---------- flat geometric copihue (bell hanging down, 3 pointed tepals) ----------
bell = [(188, 96), (212, 96), (228, 124), (242, 200), (250, 250), (274, 302), (232, 266),
        (200, 320), (168, 266), (126, 302), (150, 250), (158, 200), (172, 124)]
tips = [(274, 302), (200, 320), (126, 302)]
bell_int = [(200, 140), (200, 205), (200, 256)]
BELL_T = [(0,1,13),(1,2,13),(12,0,13),(12,13,11),(13,14,11),(13,2,14),(2,3,14),
          (11,14,10),(10,14,15),(14,3,4),(14,4,15),(10,15,8),(10,8,9),(15,4,6),(4,5,6),(15,6,7),(15,7,8)]
leaf = [(203, 60), (170, 26), (108, 34), (148, 72), (160, 48)]
LEAF_T = [(0,1,4),(4,1,2),(4,2,3),(0,4,3)]

def tip_marker(level_r):
    return lambda x, y: min(math.dist((x, y), t) for t in tips) < level_r

def build_bell(levels=(70, 50, 34, 22, 14)):
    tris = list(BELL_T); pts = list(bell) + bell_int
    for r in levels:
        pts, tris = refine(pts, tris, tip_marker(r), 1)
    return pts, tris

def build_leaf():
    tris = list(LEAF_T); pts = list(leaf)
    for r in (40, 24):
        pts, tris = refine(pts, tris, lambda x, y, r=r: math.dist((x, y), (203, 60)) < r, 1)
    return pts, tris

def polys(pts, tris, fill_fn, stroke, sw):
    s = []
    for t in tris:
        p = [pts[v] for v in t]
        c = (sum(q[0] for q in p)/3, sum(q[1] for q in p)/3)
        s.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>'
                 % (" ".join(f"{x:.1f},{y:.1f}" for x, y in p), fill_fn(*c), stroke, sw))
    return "".join(s)

bp, bt = build_bell(); lp, lt = build_leaf()
stem = '<path d="M200,96 C200,72 206,50 226,32" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
two_tone = lambda x, y: RED2 if x > 200 + 0.0 else RED

# A: flat filled, white mesh lines
A = stem.format(c=GREEN, w=5) + polys(lp, lt, lambda x, y: GREEN, PAPER, 1.4) + polys(bp, bt, two_tone, PAPER, 1.4)
# B: line art, red mesh on paper
B = stem.format(c=GREEN, w=4) + polys(lp, lt, lambda x, y: "none", GREEN, 2) + polys(bp, bt, lambda x, y: "none", RED, 2)
# C: single-colour, red only (works as stamp/favicon)
C = stem.format(c=RED, w=5) + polys(lp, lt, lambda x, y: RED, PAPER, 1.4) + polys(bp, bt, lambda x, y: RED, PAPER, 1.4)

font = 'font-family="Helvetica, Arial, sans-serif"'
def vertical(mark, name):
    open(os.path.join(out, name + ".svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="60 15 280 420"><rect x="60" y="15" width="280" height="420" fill="{PAPER}"/>{mark}'
        f'<text x="200" y="378" {font} font-size="24" font-weight="800" letter-spacing="1.5" text-anchor="middle" fill="{INK}">FINITE ELEMENT</text>'
        f'<text x="200" y="408" {font} font-size="18" font-weight="700" letter-spacing="8" text-anchor="middle" fill="{RED}">FONDA</text></svg>')
def horizontal(mark, name):
    open(os.path.join(out, name + ".svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="60 15 560 320"><rect x="60" y="15" width="560" height="320" fill="{PAPER}"/>{mark}'
        f'<text x="300" y="190" {font} font-size="96" font-weight="800" letter-spacing="3" fill="{INK}">FEF</text>'
        f'<text x="303" y="228" {font} font-size="22" font-weight="600" letter-spacing="1.5" fill="{INK}">FINITE ELEMENT</text>'
        f'<text x="303" y="256" {font} font-size="22" font-weight="700" letter-spacing="7" fill="{RED}">FONDA</text></svg>')
for m, n in [(A, "A-flat"), (B, "B-line"), (C, "C-mono")]:
    vertical(m, n + "-vertical"); horizontal(m, n + "-horizontal")
    open(os.path.join(out, n + "-mark.svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="80 15 240 315">{m}</svg>')
print(len(bt), "triangles in bell")
