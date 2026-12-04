"""Triangle central du poster (SVG en ligne), avec la règle de l'interface : trois disques centrés sur les pôles
To debate, To adopt et To reject, deux rayons (r_D pour le débat, r_C pour les deux consensus), arcs de cercle en
frontières, corde là où deux disques se coupent, zone Uncertain hors de tout disque. Nuage gris des propositions
synthétiques (Leik, redressement vertical) et zoom sur une proposition inventée. Données synthétiques."""
import os
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import geom as G
import figures_poster as FP

VW, VH = 1431, 962
L = 810
HT = L * G.H
OX, OY = 112, 96                          # sommet To debate en (OX + L/2, OY)
D = np.array([OX + L / 2, OY])
R = np.array([OX, OY + HT])
A = np.array([OX + L, OY + HT])

ZOOM = dict(num=17, titre=["Remplacer le parking de la place", "du Marché par un jardin partagé"],
            pct=[38, 8, 4, 10, 40], n=412)

# repère canonique (côté 1, y vers le haut) : To reject (0, 0), To adopt (1, 0), To debate (½, √3/2)
POLE = {"debate": np.array([.5, G.H]), "adopt": np.array([1., 0.]), "reject": np.array([0., 0.])}
SECTOR = {"debate": (240, 300), "adopt": (120, 180), "reject": (0, 60)}       # angles du secteur intérieur au triangle
EDGES = [(POLE["reject"], POLE["adopt"]), (POLE["adopt"], POLE["debate"]), (POLE["debate"], POLE["reject"])]
INK = 'stroke="var(--ink)"'


def S(c):
    """Repère canonique vers l'écran."""
    return np.array([OX + L * c[0], OY + HT - L * c[1]])


def P(w):
    w = np.asarray(w, float)
    return w[0] * R + w[1] * D + w[2] * A


def pts(poly):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in (S(c) for c in poly))


def clip(poly, keep):
    """Sutherland–Hodgman : garde la partie du polygone où keep ≥ 0 (demi-plan affine)."""
    out = []
    for i in range(len(poly)):
        a, b = np.array(poly[i - 1]), np.array(poly[i])
        fa, fb = keep(a), keep(b)
        if fb >= 0:
            if fa < 0:
                out.append(a + (b - a) * fa / (fa - fb))
            out.append(b)
        elif fa >= 0:
            out.append(a + (b - a) * fa / (fa - fb))
    return out


def power(c, k, rad):
    return float(((np.asarray(c) - POLE[k]) ** 2).sum() - rad[k] ** 2)


def inside(c, eps=1e-9):
    """Dans le triangle (bords compris)."""
    for a, b in EDGES:
        if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < -eps:
            return False
    return True


def region(k, rad, n=120):
    """Zone du verdict k : son disque, rogné par le triangle et par la corde de chaque disque voisin (règle de puissance)."""
    a0, a1 = np.radians(SECTOR[k])
    poly = [POLE[k]] + [POLE[k] + rad[k] * np.array([np.cos(a), np.sin(a)]) for a in np.linspace(a0, a1, n)]
    for a, b in EDGES:
        poly = clip(poly, lambda c, a=a, b=b: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
    for j in POLE:
        if j != k and len(poly) > 2:
            poly = clip(poly, lambda c, j=j: power(c, j, rad) - power(c, k, rad))
    return poly


def frontier(k, rad, n=2400):
    """Tronçons de l'arc du pôle k qui font vraiment frontière : dans le triangle et hors des autres disques."""
    a0, a1 = np.radians(SECTOR[k])
    runs, run = [], []
    for a in np.linspace(a0, a1, n):
        c = POLE[k] + rad[k] * np.array([np.cos(a), np.sin(a)])
        if inside(c) and all(power(c, j, rad) >= -1e-9 for j in POLE if j != k):
            run.append(c)
        elif run:
            runs.append(run); run = []
    if run:
        runs.append(run)
    out = []
    for run in runs:
        if len(run) > 1:
            p, q = S(run[0]), S(run[-1])
            out.append(f"M{p[0]:.1f} {p[1]:.1f}A{rad[k] * L:.1f} {rad[k] * L:.1f} 0 0 0 {q[0]:.1f} {q[1]:.1f}")
    return out


def chords(rad, n=400):
    """Cordes communes de deux disques qui se coupent, réduites à la partie où l'un des deux l'emporte, dans le triangle."""
    out, ks = [], list(POLE)
    for i in range(3):
        for j in range(i + 1, 3):
            a, b = ks[i], ks[j]
            if rad[a] + rad[b] <= 1 or abs(rad[a] - rad[b]) >= 1:
                continue
            u = POLE[b] - POLE[a]
            along = (1 + rad[a] ** 2 - rad[b] ** 2) / 2
            reach = np.sqrt(max(rad[a] ** 2 - along ** 2, 0))
            mid, nrm = POLE[a] + u * along, np.array([-u[1], u[0]])
            other = ks[3 - i - j]
            run = [c for c in (mid + nrm * reach * s for s in np.linspace(-1, 1, n))
                   if inside(c) and power(c, other, rad) >= power(c, a, rad)]
            if len(run) > 1:
                out.append((S(run[0]), S(run[-1])))
    return out


def dim(k, toward, r, off=30, tick=13):
    """Cote du rayon : segment parallèle au côté pôle k → toward, décalé vers l'extérieur du triangle, avec ses deux butées."""
    c0 = POLE[k]
    u = (POLE[toward] - c0) / np.linalg.norm(POLE[toward] - c0)
    third = [POLE[j] for j in POLE if j not in (k, toward)][0]
    nrm = np.array([-u[1], u[0]])
    if np.dot(nrm, third - c0) > 0:
        nrm = -nrm                                    # vers l'extérieur : à l'opposé du troisième sommet
    p, q, ns = S(c0), S(c0 + u * r), np.array([nrm[0], -nrm[1]])
    p, q = p + ns * off, q + ns * off
    seg = lambda m: f'M{m[0] - ns[0] * tick:.1f} {m[1] - ns[1] * tick:.1f}L{m[0] + ns[0] * tick:.1f} {m[1] + ns[1] * tick:.1f}'
    return f"M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}{seg(p)}{seg(q)}", p, q, ns


def rsub(s):
    return f'r<tspan baseline-shift="sub" font-size="68%">{s}</tspan>'


def build():
    props = FP.synth_props()
    T = FP.radii(props)
    rad = {"debate": T.r_d, "adopt": T.r_c, "reject": T.r_c}
    col = {"debate": "debate", "adopt": "adopt", "reject": "reject"}
    o = [f'<svg viewBox="0 0 {VW} {VH}" role="img" aria-label="Triangle des verdicts : trois disques centrés sur les sommets, '
         f'To debate de rayon {FP.fr(T.r_d)}, To adopt et To reject de même rayon {FP.fr(T.r_c)}, zone Uncertain hors des disques, '
         'nuage de propositions et zoom sur la proposition 17" xmlns="http://www.w3.org/2000/svg">']
    stops = "".join(f'<stop offset="{a}" stop-color="var(--{c})"/><stop offset="{b}" stop-color="var(--{c})"/>'
                    for a, b, c in [(0, .2, "lk1"), (.2, .4, "lk2"), (.4, .6, "lk3"), (.6, .8, "lk4"), (.8, 1, "lk5")])
    o.append(f'<defs><linearGradient id="rail" gradientUnits="userSpaceOnUse" x1="{R[0]:.1f}" y1="0" x2="{A[0]:.1f}" y2="0">{stops}</linearGradient>'
             '<marker id="fl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
             '<path d="M1 1L9 5L1 9z" fill="var(--ink)"/></marker></defs>')
    tri = " ".join(f"{x:.1f},{y:.1f}" for x, y in (D, A, R))
    # fond : tout le triangle est Uncertain, puis chaque disque recouvre sa zone
    o.append(f'<polygon points="{tri}" fill="var(--indiff)" fill-opacity=".5"/>')
    for k, op in (("debate", ".17"), ("adopt", ".2"), ("reject", ".2")):
        poly = pts(region(k, rad))
        o.append(f'<polygon points="{poly}" fill="var(--card)"/><polygon points="{poly}" fill="var(--{col[k]})" fill-opacity="{op}"/>')
    # frontières : arcs pleins à la couleur du verdict, cordes en tirets
    for a, b in chords(rad):
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="var(--mute)" stroke-width="4" stroke-dasharray="11 8"/>')
    for k in POLE:
        for d in frontier(k, rad):
            o.append(f'<path d="{d}" fill="none" stroke="var(--{col[k]})" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<polygon points="{tri}" fill="none" {INK} stroke-width="4" stroke-linejoin="round"/>')
    # nuage gris
    for x, y in (P(w) for w in T.W):
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="var(--dot)" opacity=".8"/>')
    # pôles : centres des trois cercles
    for k, v in (("debate", D), ("adopt", A), ("reject", R)):
        o.append(f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="12" fill="var(--{col[k]})" stroke="var(--card)" stroke-width="4"/>')
    # cotes des deux rayons : r_D le long du côté gauche, r_C le long des deux côtés (même rayon pour To adopt et To reject)
    for k, toward, key, anchor, s_lab in (("debate", "reject", "debate", "end", .5), ("reject", "debate", "reject", "end", .82),
                                          ("adopt", "debate", "adopt", "start", .2)):
        d, p, q, ns = dim(k, toward, rad[k])
        o.append(f'<path d="{d}" fill="none" stroke="var(--{key}-fg)" stroke-width="4" stroke-linecap="round"/>')
        m = p + (q - p) * s_lab + ns * 20
        val = FP.fr(rad[k])
        o.append(f'<text x="{m[0]:.1f}" y="{m[1] + 12:.1f}" text-anchor="{anchor}" class="tr" style="fill:var(--{key}-fg)">{rsub("D" if k == "debate" else "C")} = {val}</text>')
    # rail Likert sous la base
    yb = R[1] + 34
    o.append(f'<line x1="{R[0]:.1f}" y1="{yb:.1f}" x2="{A[0]:.1f}" y2="{yb:.1f}" stroke="url(#rail)" stroke-width="18" stroke-linecap="round"/>')
    for i in range(5):
        x = R[0] + (A[0] - R[0]) * i / 4
        o.append(f'<circle cx="{x:.1f}" cy="{yb:.1f}" r="12" fill="var(--card)" {INK} stroke-width="4"/>')
        o.append(f'<text x="{x:.1f}" y="{yb + 50:.1f}" text-anchor="middle" class="tl">{i + 1}</text>')
    for i, line in enumerate(("base : les unanimités,", "du niveau 1 au niveau 5")):
        o.append(f'<text x="{D[0]:.1f}" y="{yb + 88 + 31 * i:.1f}" text-anchor="middle" class="tc" style="font-size:24px">{line}</text>')
    # sommets et zones, aux noms de l'interface (selene-web)
    o.append(f'<text x="{D[0]:.1f}" y="{D[1] - 32:.1f}" text-anchor="middle" class="tk" style="fill:var(--debate-fg)">To debate</text>')
    o.append(f'<text x="{A[0] + 10:.1f}" y="{yb + 104:.1f}" text-anchor="end" class="tk" style="fill:var(--adopt-fg)">To adopt</text>')
    o.append(f'<text x="{R[0] - 10:.1f}" y="{yb + 104:.1f}" text-anchor="start" class="tk" style="fill:var(--reject-fg)">To reject</text>')
    cu = S((.5, G.H - T.r_d - .052))
    o.append(f'<text x="{cu[0]:.1f}" y="{cu[1]:.1f}" text-anchor="middle" class="tu">Uncertain</text>')
    # zoom sur la proposition 17
    p = np.array(ZOOM["pct"], float) / 100
    w = G.to_screen(G.tmean(p[None])[0], G.dissensus(p, "leik")[0], "leik")
    rho = G.pole_dist(w)
    verdict = {"debate": "To debate", "adopt": "To adopt", "reject": "To reject", "uncertain": "Uncertain"}[str(G.classify_discs(w, T.r_d, T.r_c))]
    zx, zy = P(w)
    o.append(f'<circle cx="{zx:.1f}" cy="{zy:.1f}" r="17" fill="var(--card)" {INK} stroke-width="7"/>')
    bx, by, bw, bh = 936, 104, 480, 560
    o.append(f'<line x1="{zx + 21:.1f}" y1="{zy + 3:.1f}" x2="{bx - 12:.1f}" y2="{by + 120:.1f}" {INK} stroke-width="4" marker-end="url(#fl)"/>')
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="16" fill="var(--card)" {INK} stroke-width="4"/>')
    o.append(f'<text x="{bx + 24}" y="{by + 52}" class="tl" style="font-size:38px">Proposition n° {ZOOM["num"]}</text>')
    for k, line in enumerate(ZOOM["titre"]):
        o.append(f'<text x="{bx + 24}" y="{by + 96 + 36 * k}" class="ts">{line}</text>')
    hx0, hy0, hw, hh = bx + 36, by + 400, bw - 72, 210
    cols = ["lk1", "lk2", "lk3", "lk4", "lk5"]
    for k in range(5):
        x = hx0 + k * hw / 5 + 8
        hgt = hh * p[k] / .5
        o.append(f'<rect x="{x:.1f}" y="{hy0 - hgt:.1f}" width="{hw / 5 - 16:.1f}" height="{hgt:.1f}" fill="var(--{cols[k]})" {INK} stroke-width="2.5"/>')
        o.append(f'<text x="{x + hw / 10 - 8:.1f}" y="{hy0 - hgt - 10:.1f}" text-anchor="middle" class="ts">{ZOOM["pct"][k]}</text>')
        o.append(f'<text x="{x + hw / 10 - 8:.1f}" y="{hy0 + 34:.1f}" text-anchor="middle" class="ts">{k + 1}</text>')
    o.append(f'<line x1="{hx0}" y1="{hy0}" x2="{hx0 + hw}" y2="{hy0}" {INK} stroke-width="2.5"/>')
    o.append(f'<text x="{bx + 24}" y="{by + bh - 70}" class="ts">n = {ZOOM["n"]} votes · ρ<tspan baseline-shift="sub" font-size="70%">D</tspan> = {FP.fr(rho[0])} ≤ {rsub("D")}</text>')
    o.append(f'<text x="{bx + 24}" y="{by + bh - 22}" class="tl" style="fill:var(--debate-fg);font-size:40px">Décision : {verdict}</text>')
    for i, line in enumerate(("points gris : 60 propositions", "synthétiques, mesure de Leik")):
        o.append(f'<text x="{bx + bw:.1f}" y="{776 + 32 * i:.1f}" text-anchor="end" class="tc" style="font-size:26px">{line}</text>')
    o.append("</svg>")
    assert verdict == "To debate", verdict
    return "\n".join(o)


if __name__ == "__main__":
    print(len(build()))
