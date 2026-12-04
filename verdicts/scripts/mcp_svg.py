"""Schéma du bloc 8 (SVG en ligne) : le collectif, le moteur SELENE et ses deux interfaces,
la datavisualisation pour l'humain et le serveur MCP pour l'agent.
Les outils cités sont ceux de `selene-mcp` (civiqhub-selene, services/mcp, version 0.1.0.dev0, docs/mcp.md au 4/12/2026)."""
import numpy as np

W, H = 1690, 950
TOOLS = ["get_verdicts", "get_item", "place_histograms", "sweep_setting", "compare_settings", "describe_pipeline", "list_datasets"]
DOC_ORDER = ["describe_pipeline", "list_datasets", "get_verdicts", "get_item", "place_histograms", "sweep_setting", "compare_settings"]
VOTES = [16, 3, 2, 4, 17]            # 42 personnes, aux proportions de la proposition n° 17 (38, 8, 4, 10, 40 %)
LANE_H, LANE_A = 240, 640            # axes des deux voies : humain en haut, agent en bas
INK = 'stroke="var(--ink)"'


def pts(*p):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in p)


def shoulders(x, y, s):
    top, bot, bw = y - .06 * s, y + .50 * s, .30 * s
    return f"M{x - bw:.1f} {bot:.1f}Q{x - bw:.1f} {top:.1f} {x:.1f} {top:.1f}Q{x + bw:.1f} {top:.1f} {x + bw:.1f} {bot:.1f}Z"


def person(x, y, s, fill, sw=2):
    return (f'<circle cx="{x:.1f}" cy="{y - .30 * s:.1f}" r="{.17 * s:.1f}" fill="{fill}" {INK} stroke-width="{sw}"/>'
            f'<path d="{shoulders(x, y, s)}" fill="{fill}" {INK} stroke-width="{sw}" stroke-linejoin="round"/>')


def agent(x, y, s, sw=4):
    hw, hh, cy = .25 * s, .19 * s, y - .30 * s
    o = [f'<line x1="{x:.1f}" y1="{cy - hh:.1f}" x2="{x:.1f}" y2="{cy - hh - .10 * s:.1f}" {INK} stroke-width="{sw}"/>',
         f'<circle cx="{x:.1f}" cy="{cy - hh - .13 * s:.1f}" r="{.04 * s:.1f}" fill="var(--ink)"/>',
         f'<rect x="{x - hw:.1f}" y="{cy - hh:.1f}" width="{2 * hw:.1f}" height="{2 * hh:.1f}" rx="{.07 * s:.1f}" fill="var(--hbar)" {INK} stroke-width="{sw}"/>']
    for dx in (-.10, .10):
        o.append(f'<circle cx="{x + dx * s:.1f}" cy="{cy:.1f}" r="{.04 * s:.1f}" fill="var(--onc)"/>')
    o.append(f'<path d="{shoulders(x, y + .08 * s, s)}" fill="var(--hbar)" {INK} stroke-width="{sw}" stroke-linejoin="round"/>')
    return "".join(o)


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {INK} stroke-width="4" marker-end="url(#mcpar)"/>'


def text(x, y, s, cls="ts", anchor="middle", style=""):
    st = f' style="{style}"' if style else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="{cls}"{st}>{s}</text>'


def mini_triangle(x0, y0, w, h):
    """Vignette du triangle des verdicts, règle des trois disques : un secteur par pôle, la zone Uncertain au centre."""
    w = min(w, h / .866)                                   # équilatéral, centré dans la boîte
    x0 += 0
    cx, yb = x0 + w / 2, y0 + .866 * w
    D, R, A = (cx, y0), (x0, yb), (x0 + w, yb)
    rd, rc = .476 * w, .5 * w
    sect = [("debate", D, (D[0] - .5 * rd, D[1] + .866 * rd), (D[0] + .5 * rd, D[1] + .866 * rd), rd, 0),
            ("reject", R, (R[0] + rc, R[1]), (R[0] + .5 * rc, R[1] - .866 * rc), rc, 0),
            ("adopt", A, (A[0] - rc, A[1]), (A[0] - .5 * rc, A[1] - .866 * rc), rc, 1)]
    o = [f'<polygon points="{pts(D, A, R)}" fill="var(--indiff)"/>']
    for key, c, p, q, r, sw in sect:
        d = f"M{c[0]:.1f} {c[1]:.1f}L{p[0]:.1f} {p[1]:.1f}A{r:.1f} {r:.1f} 0 0 {sw} {q[0]:.1f} {q[1]:.1f}Z"
        o.append(f'<path d="{d}" fill="var(--card)"/><path d="{d}" fill="var(--{key})" fill-opacity=".42"/>')
    o.append(f'<polygon points="{pts(D, A, R)}" fill="none" {INK} stroke-width="3.5" stroke-linejoin="round"/>')
    for u, v in [(.5, .2), (.44, .33), (.57, .36), (.2, .8), (.3, .62), (.26, .9), (.72, .7), (.8, .86), (.66, .58),
                 (.75, .93), (.5, .62), (.88, .93)]:
        o.append(f'<circle cx="{x0 + u * w:.1f}" cy="{y0 + v * .866 * w - 4:.1f}" r="5" fill="var(--ink)" opacity=".75"/>')
    return "".join(o)


def mini_hist(x0, yb, w, h):
    pct, o = [38, 8, 4, 10, 40], []
    for k, v in enumerate(pct):
        bh = h * v / max(pct)
        o.append(f'<rect x="{x0 + k * w / 5 + 4:.1f}" y="{yb - bh:.1f}" width="{w / 5 - 8:.1f}" height="{bh:.1f}" fill="var(--lk{k + 1})" {INK} stroke-width="2.5"/>')
    o.append(f'<line x1="{x0 - 6:.1f}" y1="{yb:.1f}" x2="{x0 + w + 6:.1f}" y2="{yb:.1f}" {INK} stroke-width="3"/>')
    return "".join(o)


def build():
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Les votes agrégés de N humains entrent dans SELENE, qui en tire des verdicts. '
         'Deux interfaces les rendent lisibles : la datavisualisation pour un humain, le serveur MCP pour un agent. '
         'Un seul agent lit ainsi tout un collectif." xmlns="http://www.w3.org/2000/svg">',
         '<defs><marker id="mcpar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         '<path d="M1 1L9 5L1 9z" fill="var(--ink)"/></marker></defs>']

    # le collectif : N humains, chacun avec son vote (couleurs de l'échelle de Likert)
    levels = np.repeat(np.arange(5), VOTES)
    np.random.default_rng(20261203).shuffle(levels)
    cx_c, mid = 150, (LANE_H + LANE_A) / 2
    o.append(text(cx_c, 200, "Le collectif", "tl"))
    for i, lv in enumerate(levels):
        r, c = divmod(i, 6)
        o.append(person(cx_c + (c - 2.5) * 46, mid - 186 + r * 62, 50, f"var(--lk{lv + 1})"))
    o.append(text(cx_c, 708, "N humains", "tl"))
    o.append(text(cx_c, 746, "un vote de 1 à 5"))

    # le moteur
    bx, bw_ = 440, 290
    o.append(arrow(296, mid, bx - 10, mid))
    o.append(text((296 + bx) / 2, mid - 18, "votes"))
    o.append(text((296 + bx) / 2, mid + 38, "agrégés"))
    o.append(f'<rect x="{bx}" y="90" width="{bw_}" height="700" rx="14" fill="var(--soft)" {INK} stroke-width="4"/>')
    mx = bx + bw_ / 2
    o.append(text(mx, 190, "SELENE", "gk"))
    o.append(text(mx, 232, "blocs 1 à 7", "ts", style="fill:var(--mute)"))
    o.append(mini_hist(mx - 85, 430, 170, 140))
    o.append(arrow(mx, 460, mx, 522))
    o.append(text(mx, 584, "position t"))
    o.append(text(mx, 626, "dissensus d"))
    o.append(text(mx, 692, "verdict", "tl"))

    # les deux interfaces et leurs lecteurs
    ix, iw, rx_ = 880, 370, 1580
    for lane in (LANE_H, LANE_A):
        o.append(arrow(bx + bw_, lane, ix - 10, lane))
        o.append(text((bx + bw_ + ix) / 2, lane - 18, "verdicts"))
        o.append(arrow(ix + iw + 8, lane - 18, 1462, lane - 18))
        o.append(arrow(1470, lane + 18, ix + iw + 16, lane + 18))
    o.append(f'<rect x="{ix}" y="{LANE_H - 150}" width="{iw}" height="300" rx="14" fill="var(--card)" {INK} stroke-width="4"/>')
    o.append(text(ix + 24, LANE_H - 98, "Datavisualisation", "tl", "start"))
    o.append(mini_triangle(ix + iw / 2 - 100, LANE_H - 80, 200, 174))
    o.append(text(ix + iw / 2, LANE_H + 130, "le triangle des verdicts", "ts", style="font-size:26px"))
    o.append(f'<rect x="{ix}" y="{LANE_A - 150}" width="{iw}" height="300" rx="14" fill="var(--hbar)" {INK} stroke-width="4"/>')
    o.append(text(ix + 24, LANE_A - 98, "Serveur MCP", "tl", "start", "fill:var(--onc)"))
    for k, name in enumerate(TOOLS):
        o.append(text(ix + 24, LANE_A - 56 + 31 * k, name, "gm", "start", "fill:var(--onc)"))
    lx = (ix + iw + 1470) / 2
    o.append(text(lx, LANE_H - 38, "image"))
    o.append(text(lx, LANE_H + 56, "geste : rayons"))
    o.append(text(lx, LANE_A - 38, "JSON"))
    o.append(text(lx, LANE_A + 56, "appel : réglages", "ts", style="font-size:26px"))
    o.append(person(rx_, LANE_H - 14, 150, "var(--soft)", sw=4))
    o.append(text(rx_, LANE_H + 108, "Un humain", "tl"))
    o.append(agent(rx_, LANE_A - 22, 150))
    o.append(text(rx_, LANE_A + 108, "Un agent", "tl"))

    # one-to-many : un seul agent relié à tout le collectif
    yl = 868
    o.append(f'<path d="M{cx_c} 770V{yl}H{rx_}V{LANE_A + 130}" fill="none" {INK} stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{cx_c}" cy="770" r="8" fill="var(--ink)"/><circle cx="{rx_}" cy="{LANE_A + 130}" r="8" fill="var(--ink)"/>')
    o.append(text((cx_c + rx_) / 2, yl + 58, "One-to-many : un agent, N humains", "gb"))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    print(len(build()))
