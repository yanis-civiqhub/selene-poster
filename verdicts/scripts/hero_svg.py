"""Triangle central du poster (SVG en ligne) : régions de décision τ / δ, rail de consensus, points d'exemple et un
point Uncertain avec son nuage a posteriori. Projection A (camps) pour les exemples. Données synthétiques."""
import math
import random

L = 880
H = L * math.sqrt(3) / 2
OX, OY = 150, 168
D = (OX, OY)
A = (OX + L, OY)
R = (OX + L / 2, OY + H)
TAU, DL = 0.40, 0.15


def P(wR, wD, wA):
    return (wR * R[0] + wD * D[0] + wA * A[0], wR * R[1] + wD * D[1] + wA * A[1])


def Pe(wD, e):
    return P((1 - wD - e) / 2, wD, (1 - wD + e) / 2)


def pts(*ps):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)


def a_map(p):
    g, n0, f = p[0] + p[1], p[2], p[3] + p[4]
    m = min(f, g)
    return (g - m + n0 / 2, 2 * m, f - m + n0 / 2)


def build():
    o = []
    o.append('<svg viewBox="0 0 1431 1050" role="img" aria-label="Triangle des verdicts : régions To debate, To adopt, To reject, '
             'bande indifférente, rail de consensus et un point Uncertain" xmlns="http://www.w3.org/2000/svg">')
    stops = "".join(f'<stop offset="{a}" stop-color="var(--{c})"/><stop offset="{b}" stop-color="var(--{c})"/>'
                    for a, b, c in [(0, .2, "lk1"), (.2, .4, "lk2"), (.4, .6, "lk3"), (.6, .8, "lk4"), (.8, 1, "lk5")])
    o.append(f'<defs><linearGradient id="rail" gradientUnits="userSpaceOnUse" x1="{R[0]:.1f}" y1="{R[1]:.1f}" x2="{A[0]:.1f}" y2="{A[1]:.1f}">{stops}</linearGradient></defs>')
    deb = [D, Pe(TAU, -(1 - TAU)), Pe(TAU, 1 - TAU)]
    ad = [Pe(TAU, DL), Pe(TAU, 1 - TAU), A, Pe(0, DL)]
    rj = [Pe(TAU, -DL), Pe(TAU, -(1 - TAU)), R, Pe(0, -DL)]
    band = [Pe(TAU, -DL), Pe(TAU, DL), Pe(0, DL), Pe(0, -DL)]
    o.append(f'<polygon points="{pts(*deb)}" fill="var(--debate)" fill-opacity=".14"/>')
    o.append(f'<polygon points="{pts(*ad)}" fill="var(--adopt)" fill-opacity=".18"/>')
    o.append(f'<polygon points="{pts(*rj)}" fill="var(--reject)" fill-opacity=".17"/>')
    o.append(f'<polygon points="{pts(*band)}" fill="var(--indiff)" fill-opacity=".75"/>')
    o.append(f'<polygon points="{pts(D, A, R)}" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/>')
    t1, t2 = Pe(TAU, -(1 - TAU)), Pe(TAU, 1 - TAU)
    o.append(f'<line x1="{t1[0]:.1f}" y1="{t1[1]:.1f}" x2="{t2[0]:.1f}" y2="{t2[1]:.1f}" stroke="var(--debate-fg)" stroke-width="5" stroke-dasharray="16 9"/>')
    for s in (-1, 1):
        a, b = Pe(TAU, s * DL), Pe(0, s * DL)
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="var(--mute)" stroke-width="4" stroke-dasharray="12 9"/>')
    # rail
    nx, ny, off = 0.866, 0.5, 34
    r0 = (R[0] + nx * off, R[1] + ny * off)
    a0 = (A[0] + nx * off, A[1] + ny * off)
    o.append(f'<line x1="{r0[0]:.1f}" y1="{r0[1]:.1f}" x2="{a0[0]:.1f}" y2="{a0[1]:.1f}" stroke="url(#rail)" stroke-width="20" stroke-linecap="round"/>')
    for i in range(5):
        f = i / 4
        x = r0[0] + (a0[0] - r0[0]) * f
        y = r0[1] + (a0[1] - r0[1]) * f
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="var(--card)" stroke="var(--ink)" stroke-width="4"/>')
        o.append(f'<text x="{x + nx * 40:.1f}" y="{y + ny * 40 + 11:.1f}" class="tl">{i + 1}</text>')
    mx, my = (r0[0] + a0[0]) / 2 + nx * 96, (r0[1] + a0[1]) / 2 + ny * 96
    ang = math.degrees(math.atan2(a0[1] - r0[1], a0[0] - r0[0]))
    o.append(f'<text transform="translate({mx:.1f},{my:.1f}) rotate({ang:.1f})" text-anchor="middle" class="tc">rail du consensus</text>')

    def lab(p, txt, sub, cls="trg"):
        o.append(f'<text x="{p[0]:.1f}" y="{p[1]:.1f}" text-anchor="middle" class="{cls}">{txt}</text>')
        if sub:
            o.append(f'<text x="{p[0]:.1f}" y="{p[1] + 36:.1f}" text-anchor="middle" class="ts">{sub}</text>')

    lab(Pe(0.58, -0.22), "w<tspan baseline-shift=\"sub\" font-size=\"70%\">D</tspan> ≥ τ", "aire 36 %")
    lab(Pe(0.2, 0.42), "e ≥ δ", "aire 26 %")
    lab(Pe(0.26, -0.37), "e ≤ −δ", "aire 26 %")
    bp = Pe(0.19, 0)
    o.append(f'<text x="{bp[0]:.1f}" y="{bp[1] + 11:.1f}" text-anchor="middle" class="ts">|e| &lt; δ</text>')
    tl = Pe(TAU, -(1 - TAU))
    o.append(f'<text x="{tl[0] - 20:.1f}" y="{tl[1] + 12:.1f}" text-anchor="end" class="tdeb">τ = 0,40</text>')
    dl_ = Pe(0.0, -DL)
    o.append(f'<text x="{dl_[0] - 22:.1f}" y="{dl_[1] + 12:.1f}" text-anchor="end" class="tx">δ = 0,15</text>')

    # sommets (noms de l'interface)
    o.append(f'<text x="{D[0] - 10:.1f}" y="{D[1] - 62:.1f}" class="tk" style="fill:var(--debate-fg)">To debate</text>')
    o.append(f'<text x="{D[0] - 10:.1f}" y="{D[1] - 24:.1f}" class="ts">camp minoritaire ≥ τ/2</text>')
    o.append(f'<text x="{A[0] + 10:.1f}" y="{A[1] - 62:.1f}" text-anchor="end" class="tk" style="fill:var(--adopt-fg)">To adopt</text>')
    o.append(f'<text x="{A[0] + 10:.1f}" y="{A[1] - 24:.1f}" text-anchor="end" class="ts">consensus pour</text>')
    o.append(f'<text x="{R[0] - 60:.1f}" y="{R[1] + 40:.1f}" text-anchor="end" class="tk" style="fill:var(--reject-fg)">To reject</text>')
    o.append(f'<text x="{R[0] - 60:.1f}" y="{R[1] + 76:.1f}" text-anchor="end" class="ts">consensus contre :</text>')
    o.append(f'<text x="{R[0] - 60:.1f}" y="{R[1] + 108:.1f}" text-anchor="end" class="ts">rejeter est un accord</text>')

    # exemples (projection A)
    ex = [((.05, .05, .1, .4, .4), "adopt"), ((.05, .1, .7, .1, .05), "mute"), ((.3, .2, .1, .2, .2), "debate"),
          ((.55, .25, .1, .05, .05), "reject"), ((.2, .2, .2, .2, .2), "debate"), ((.05, .1, .25, .4, .2), "adopt"),
          ((.4, .35, .15, .1, 0), "reject")]
    for p, c in ex:
        x, y = P(*a_map(p))
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="var(--card)" stroke="var(--{c})" stroke-width="9"/>')
    # point incertain + nuage
    rnd = random.Random(20261203)
    c = (1, 1, 3, 6, 4)
    cx, cy = P(*a_map([v / 15 for v in c]))
    for _ in range(46):
        g = [rnd.gammavariate(v + 0.5, 1) for v in c]
        s = sum(g)
        x, y = P(*a_map([v / s for v in g]))
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="var(--unsure)" opacity=".8"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="16" fill="var(--card)" stroke="var(--unsure)" stroke-width="6" stroke-dasharray="7 5"/>')
    ux, uy = 600, 44
    o.append(f'<line x1="{cx - 6:.1f}" y1="{cy - 18:.1f}" x2="{ux + 70:.1f}" y2="{uy + 40:.1f}" stroke="var(--mute)" stroke-width="3"/>')
    o.append(f'<text x="{ux:.1f}" y="{uy:.1f}" text-anchor="middle" class="tu">Uncertain</text>')
    o.append(f'<text x="{ux:.1f}" y="{uy + 32:.1f}" text-anchor="middle" class="ts">n = 15 : certitude 67 %</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    print(len(build()))
