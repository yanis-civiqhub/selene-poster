"""Triangle central du poster (SVG en ligne), régions aux noms de l'interface : To debate / To adopt / To reject / Indifferent
fixées par les seuils du bloc 7, nuage gris des propositions synthétiques (Leik, redressement vertical) et zoom sur
une proposition inventée avec son histogramme et sa décision. Données synthétiques."""
import os
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import geom as G
import figures_poster as FP

L = 760
HT = L * np.sqrt(3) / 2
OX, OY = 70, 175                          # sommet To debate en (OX + L/2, OY)
D = np.array([OX + L / 2, OY])
R = np.array([OX, OY + HT])
A = np.array([OX + L, OY + HT])

ZOOM = dict(num=17, titre=["Remplacer le parking de la place", "du Marché par un jardin partagé"],
            pct=[38, 8, 4, 10, 40], n=412)


def P(w):
    w = np.asarray(w, float)
    return w[0] * R + w[1] * D + w[2] * A


def Pe(wd, e):
    return P([(1 - wd - e) / 2, wd, (1 - wd + e) / 2])


def clip(poly, keep):
    """Sutherland–Hodgman dans le plan (w_D, e) : keep(x) = valeur signée >= 0 à garder (demi-plan affine)."""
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


def region(*halfplanes):
    poly = [np.array([0., -1.]), np.array([0., 1.]), np.array([1., 0.])]    # triangle entier en (w_D, e)
    for h in halfplanes:
        poly = clip(poly, h)
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in (Pe(*q) for q in poly))


def build():
    props = FP.synth_props()
    tau, delta, W, *_ = FP.thresholds(props)
    o = ['<svg viewBox="0 0 1431 1045" role="img" aria-label="Triangle des verdicts : régions To debate, To adopt, '
         'To reject et Indifferent, nuage de propositions et zoom sur la proposition 17" xmlns="http://www.w3.org/2000/svg">']
    stops = "".join(f'<stop offset="{a}" stop-color="var(--{c})"/><stop offset="{b}" stop-color="var(--{c})"/>'
                    for a, b, c in [(0, .2, "lk1"), (.2, .4, "lk2"), (.4, .6, "lk3"), (.6, .8, "lk4"), (.8, 1, "lk5")])
    o.append(f'<defs><linearGradient id="rail" gradientUnits="userSpaceOnUse" x1="{R[0]:.1f}" y1="0" x2="{A[0]:.1f}" y2="0">{stops}</linearGradient>'
             '<marker id="fl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
             '<path d="M1 1L9 5L1 9z" fill="var(--ink)"/></marker></defs>')
    o.append(f'<polygon points="{region(lambda q: q[0] - tau)}" fill="var(--debate)" fill-opacity=".16"/>')
    o.append(f'<polygon points="{region(lambda q: tau - q[0], lambda q: q[1] - delta)}" fill="var(--adopt)" fill-opacity=".18"/>')
    o.append(f'<polygon points="{region(lambda q: tau - q[0], lambda q: -delta - q[1])}" fill="var(--reject)" fill-opacity=".17"/>')
    o.append(f'<polygon points="{region(lambda q: tau - q[0], lambda q: delta - q[1], lambda q: q[1] + delta)}" fill="var(--indiff)" fill-opacity=".35"/>')
    tri = " ".join(f"{x:.1f},{y:.1f}" for x, y in (D, A, R))
    o.append(f'<polygon points="{tri}" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/>')
    t1, t2 = Pe(tau, -(1 - tau)), Pe(tau, 1 - tau)
    o.append(f'<line x1="{t1[0]:.1f}" y1="{t1[1]:.1f}" x2="{t2[0]:.1f}" y2="{t2[1]:.1f}" stroke="var(--debate-fg)" stroke-width="5" stroke-dasharray="16 9"/>')
    for s in (-1, 1):
        a, b = Pe(0, s * delta), Pe(1 - delta, s * delta)
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="var(--mute)" stroke-width="4" stroke-dasharray="12 9"/>')
    # nuage gris
    X = np.array([P(w) for w in W])
    for x, y in X:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#8E8E8E" opacity=".75"/>')
    # rail Likert sous la base
    yb = R[1] + 30
    o.append(f'<line x1="{R[0]:.1f}" y1="{yb:.1f}" x2="{A[0]:.1f}" y2="{yb:.1f}" stroke="url(#rail)" stroke-width="18" stroke-linecap="round"/>')
    for i in range(5):
        x = R[0] + (A[0] - R[0]) * i / 4
        o.append(f'<circle cx="{x:.1f}" cy="{yb:.1f}" r="12" fill="var(--card)" stroke="var(--ink)" stroke-width="4"/>')
        o.append(f'<text x="{x:.1f}" y="{yb + 50:.1f}" text-anchor="middle" class="tl">{i + 1}</text>')
    o.append(f'<text x="{R[0] - 50:.1f}" y="{yb + 150:.1f}" class="tc">base : les unanimités, de « pas du tout d’accord » (1) à « tout à fait d’accord » (5)</text>')
    # sommets et régions, aux noms de l'interface (selene-web)
    o.append(f'<text x="{D[0]:.1f}" y="{D[1] - 26:.1f}" text-anchor="middle" class="tk" style="fill:var(--debate-fg)">To debate</text>')
    o.append(f'<text x="{A[0] + 10:.1f}" y="{yb + 102:.1f}" text-anchor="end" class="tk" style="fill:var(--adopt-fg)">To adopt</text>')
    o.append(f'<text x="{R[0] - 10:.1f}" y="{yb + 102:.1f}" text-anchor="start" class="tk" style="fill:var(--reject-fg)">To reject</text>')
    c = Pe(.07, 0)
    o.append(f'<text x="{c[0]:.1f}" y="{c[1] + 8:.1f}" text-anchor="middle" class="ts" style="font-weight:700">Indifferent</text>')
    o.append(f'<text x="{t2[0] + 18:.1f}" y="{t2[1] + 12:.1f}" class="tdeb">τ = {FP.fr(tau)}</text>')
    q = Pe(0, delta)
    o.append(f'<text x="{q[0] + 14:.1f}" y="{q[1] - 14:.1f}" text-anchor="start" class="ts">δ = {FP.fr(delta)}</text>')
    q = Pe(0, -delta)
    o.append(f'<text x="{q[0] - 14:.1f}" y="{q[1] - 14:.1f}" text-anchor="end" class="ts">−δ</text>')
    # zoom sur la proposition 17
    p = np.array(ZOOM["pct"], float) / 100
    w = G.to_screen(G.tmean(p[None])[0], G.dissensus(p, "leik")[0], "leik")
    e = w[2] - w[0]
    verdict = "To debate" if w[1] >= tau else ("To adopt" if e >= delta else ("To reject" if e <= -delta else "Indifferent"))
    zx, zy = P(w)
    o.append(f'<circle cx="{zx:.1f}" cy="{zy:.1f}" r="17" fill="var(--card)" stroke="var(--ink)" stroke-width="7"/>')
    bx, by, bw, bh = 900, 250, 510, 560
    o.append(f'<line x1="{zx + 20:.1f}" y1="{zy:.1f}" x2="{bx - 12:.1f}" y2="{by + 120:.1f}" stroke="var(--ink)" stroke-width="4" marker-end="url(#fl)"/>')
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="var(--card)" stroke="var(--ink)" stroke-width="4"/>')
    o.append(f'<text x="{bx + 24}" y="{by + 52}" class="tl" style="font-size:38px">Proposition n° {ZOOM["num"]}</text>')
    for k, line in enumerate(ZOOM["titre"]):
        o.append(f'<text x="{bx + 24}" y="{by + 96 + 36 * k}" class="ts">{line}</text>')
    hx0, hy0, hw, hh = bx + 40, by + 400, bw - 80, 210
    cols = ["lk1", "lk2", "lk3", "lk4", "lk5"]
    for k in range(5):
        x = hx0 + k * hw / 5 + 8
        hgt = hh * p[k] / .5
        o.append(f'<rect x="{x:.1f}" y="{hy0 - hgt:.1f}" width="{hw / 5 - 16:.1f}" height="{hgt:.1f}" fill="var(--{cols[k]})" stroke="var(--ink)" stroke-width="2.5"/>')
        o.append(f'<text x="{x + hw / 10 - 8:.1f}" y="{hy0 - hgt - 10:.1f}" text-anchor="middle" class="ts">{ZOOM["pct"][k]}</text>')
        o.append(f'<text x="{x + hw / 10 - 8:.1f}" y="{hy0 + 34:.1f}" text-anchor="middle" class="ts">{k + 1}</text>')
    o.append(f'<line x1="{hx0}" y1="{hy0}" x2="{hx0 + hw}" y2="{hy0}" stroke="var(--ink)" stroke-width="2.5"/>')
    o.append(f'<text x="{bx + 24}" y="{by + bh - 70}" class="ts">n = {ZOOM["n"]} votes · w<tspan baseline-shift="sub" font-size="70%">D</tspan> = {FP.fr(w[1])} ≥ τ</text>')
    o.append(f'<text x="{bx + 24}" y="{by + bh - 22}" class="tl" style="fill:var(--debate-fg);font-size:40px">Décision : {verdict}</text>')
    o.append(f'<text x="{bx + bw / 2:.1f}" y="{by + bh + 44}" text-anchor="middle" class="tc" style="font-size:26px">points gris : 60 propositions synthétiques</text>')
    o.append("</svg>")
    assert verdict == "To debate", verdict
    return "\n".join(o)


if __name__ == "__main__":
    print(len(build()))
