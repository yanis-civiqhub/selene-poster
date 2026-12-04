"""Figures du poster v2 « triangle des verdicts » (données synthétiques, graine 20261203).

p2 quatre mesures sur six distributions · p3 quatre histogrammes témoins dans les quatre domaines (t, d)
p5 redressement générique sur les quatre écrans · p7 deux rayons réglés par budgets (données synthétiques). Taille de police pensée pour l'affichage : une figure d'une colonne
(8,6 in) occupe ~1300 px du canevas A0, une figure de deux colonnes (17,6 in) ~2700 px.
Usage : python figures_poster.py [p1 p2 ...]  (sans argument : tout)."""
import sys
sys.dont_write_bytecode = True
import os
import json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import geom as G

plt = G.style()
import matplotlib as mpl  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

plt.rcParams.update({"font.size": 16, "axes.titlesize": 19, "axes.labelsize": 16, "xtick.labelsize": 14,
                     "ytick.labelsize": 14, "legend.fontsize": 14, "axes.titleweight": "bold", "mathtext.default": "regular"})
INK, MUTED, GRID = G.INK, G.MUTED, G.GRID
LK = G.LIKERT
DENS = LinearSegmentedColormap.from_list("dens", G.DENS_COLORS)
RNG = np.random.default_rng(G.SEED + 20)
LEIK_C = G.LEIK_C
H = G.H


def save(fig, name):
    G.save(fig, name, sub="")
    plt.close(fig)


def bars(ax, p, w=0.78, labels=True, fs=14, colors=LK):
    x = np.arange(1, 6)
    ax.bar(x, p, width=w, color=colors, edgecolor=INK, linewidth=1.2, zorder=3)
    ax.set_xticks(x)
    ax.set_xlim(0.35, 5.65)
    ax.spines["left"].set_visible(False)
    ax.set_yticks([])
    ax.tick_params(length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)


def fr(x, n=2):
    return f"{x:.{n}f}".replace(".", ",")


def luminance(h):
    """Luminance relative (WCAG) d'une couleur #RRGGBB : choisit l'encre d'une étiquette posée sur un aplat."""
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * r + .7152 * g + .0722 * b


def swatch(ax, x, y, col, s=210, transform=None):
    """Pastille carrée d'une mesure : sa nuance, cernée de carbone, à côté de son nom (blocs 2, 3 et 4)."""
    ax.scatter([x], [y], s=s, marker="s", color=col, edgecolor=G.MEAS_EDGE, lw=1.1, zorder=9, clip_on=False,
               **({} if transform is None else {"transform": transform}))


MEAS = [("leik", "Leik", LEIK_C), ("gini", "Gini", G.GINI_C), ("tw", "Tastle–Wierman", G.TW_C), ("vde", "van der Eijk", G.VDE_C)]


# ------------------------------------------------------------------ p2 : quatre mesures de dissensus, six distributions
MESURES = [("Leik", G.leik_d, LEIK_C), ("Gini", G.gini_d, G.GINI_C),
           ("Tastle–Wierman", G.tw_d, G.TW_C), ("van der Eijk", lambda p: G.dissensus(p, "vde")[0], G.VDE_C)]
DIST6 = [("Uniforme", [20, 20, 20, 20, 20]), ("Centre + extrêmes", [25, 0, 50, 0, 25]), ("Clivage 2–4", [0, 50, 0, 50, 0]),
         ("Neutre + pour", [0, 0, 50, 20, 30]), ("Voisins 3–4", [0, 0, 50, 50, 0]), ("10 % à 4, 90 % à 5", [0, 0, 0, 10, 90])]


def p2():
    fig = plt.figure(figsize=(8.6, 4.1))
    for m, (nm, _, col) in enumerate(MESURES):
        fig.patches.append(Rectangle((.03 + m * .245, .948), .022, .036, transform=fig.transFigure, fc=col, ec=G.MEAS_EDGE, lw=.9, figure=fig))
        fig.text(.058 + m * .245, .966, nm, ha="left", va="center", fontsize=14.5, fontweight="bold")
    for j, (nm, pct) in enumerate(DIST6):
        r, c = divmod(j, 3)
        x0, y0 = .03 + c * .33, .455 - r * .455
        p = np.array(pct, float) / 100
        ax = fig.add_axes([x0, y0 + .27, .29, .095])
        bars(ax, p, w=.86)
        ax.set_xticks([]); ax.set_ylim(0, 1)
        ax.set_title(nm, fontsize=15, loc="left", pad=4, fontfamily=G.DISP)
        bx = fig.add_axes([x0, y0, .29, .26])
        vals = [float(f(p)) for _, f, _ in MESURES]
        ys = np.arange(4)[::-1]
        bx.barh(ys, vals, color=[mc for *_, mc in MESURES], height=.7, edgecolor=G.MEAS_EDGE, lw=.9, zorder=3)
        for y, v, (*_, mc) in zip(ys, vals, MESURES):
            if v > .7:
                bx.text(v - .03, y, fr(v), ha="right", va="center", fontsize=13, fontweight="bold", zorder=4,
                        color="white" if luminance(mc) < .4 else INK)
            else:
                bx.text(v + .03, y, fr(v), ha="left", va="center", fontsize=13, fontweight="bold", color=INK, zorder=4)
        bx.set_xlim(0, 1); bx.set_ylim(-.6, 3.6)
        bx.set_yticks([]); bx.set_xticks([0, .5, 1]); bx.set_xticklabels([])
        bx.grid(axis="x", color=GRID, zorder=0)
        for s in ("top", "right", "left"):
            bx.spines[s].set_visible(False)
    save(fig, "p2_mesures")


# ------------------------------------------------------------------ quatre histogrammes témoins (p3, p5)
# Chaque histogramme a sa forme (rond, carré, triangle, losange) et son numéro : la même forme le repère dans les quatre
# domaines du bloc 3 et sur les quatre écrans du bloc 4. La forme porte l'identité, pas la couleur.
EXAMPLES = [("1", "o", "Unanimité : adopter", [0, 0, 0, 0, 100]),
            ("2", "s", "Consensus : rejet tiède", [10, 60, 20, 8, 2]),
            ("3", "^", "Dissensus : deux camps", [45, 5, 0, 5, 45]),
            ("4", "D", "Dissensus : uniforme", [20, 20, 20, 20, 20])]
EX_P = np.array([e[3] for e in EXAMPLES], float) / 100
SHAPE_K = {"o": 1.0, "s": .86, "^": 1.12, "D": .66}        # aires équilibrées à l'œil
SHAPE_DY = {"o": 0, "s": 0, "^": -.115, "D": 0}             # le chiffre descend vers le centre de gravité du triangle


def shape_marker(ax, x, y, j, s=420, fs=13.5, color=INK, z=8, transform=None):
    """Repère de l'histogramme témoin j : sa forme, pleine, et son numéro en blanc."""
    num, mk = EXAMPLES[j][0], EXAMPLES[j][1]
    kw = {} if transform is None else {"transform": transform}
    ax.scatter([x], [y], s=s * SHAPE_K[mk], marker=mk, color=color, edgecolor="white", lw=1.8, zorder=z, clip_on=False, **kw)
    ax.annotate(num, (x, y), xytext=(0, SHAPE_DY[mk] * np.sqrt(s)), textcoords="offset points", ha="center", va="center",
                fontsize=fs, fontweight="bold", color="white", zorder=z + 1, annotation_clip=False,
                **({} if transform is None else {"xycoords": transform}))


def band_label(fig, y, txt):
    fig.text(.012, y, txt, ha="left", va="center", fontsize=15, fontweight="semibold", color=MUTED)
    fig.add_artist(mpl.lines.Line2D([.012, .988], [y - .028, y - .028], color=GRID, lw=1.6, transform=fig.transFigure))


def hist_cards(fig, y0, h, x0=.012, step=.2467, w=.236, fs=18):
    """Rangée des quatre histogrammes témoins : une carte par histogramme, avec sa forme en repère."""
    for j, (num, mk, nm, pct) in enumerate(EXAMPLES):
        card = fig.add_axes([x0 + j * step, y0, w, h]); card.axis("off"); card.set_xlim(0, 1); card.set_ylim(0, 1)
        card.add_patch(FancyBboxPatch((.004, .01), .992, .98, boxstyle="round,pad=0,rounding_size=.035", fc=SOFT, ec="none",
                                      mutation_aspect=w * P3_SIZE[0] / (h * P3_SIZE[1]), zorder=0))
        shape_marker(card, .085, .845, j, s=1150, fs=20, transform=card.transAxes)
        card.text(.16, .845, nm, ha="left", va="center", fontsize=fs, fontfamily=G.DISP, color=INK)
        ax = fig.add_axes([x0 + j * step + .028, y0 + .14 * h, w - .056, .56 * h])
        p = np.array(pct, float) / 100
        bars(ax, p, w=.8)
        ax.patch.set_alpha(0)
        ax.set_ylim(0, 1.2)
        ax.set_xticklabels(["1", "2", "3", "4", "5"], fontsize=14.5, color=MUTED)
        ax.spines["bottom"].set_color(INK)
        for k in range(5):
            ax.text(k + 1, p[k] + .035, f"{pct[k]} %", ha="center", va="bottom", fontsize=14.5, color=INK, fontweight="medium")


# ------------------------------------------------------------------ p3 : quatre histogrammes, quatre domaines (t, d)
DOM_SUB = {"leik": "triangle, encoches de ¼", "gini": "cloche 4t(1−t), arches de ¼",
           "tw": "cloche d'entropie H(t)", "vde": "triangle, encoches de ⅛"}
EXACT = {"leik": (True, True), "gini": (True, True), "tw": (True, False), "vde": (False, False)}
SOFT = "#F5F5F5"                                           # neutral-100
P3_SIZE = (17.4, 6.58)
DOM_FILL = "#EBEBEB"                                       # intérieur des domaines : carbone à 8 %


def p3():
    t = G.tmean(EX_P)
    fig = plt.figure(figsize=P3_SIZE)
    band_label(fig, .975, "Quatre histogrammes témoins, chacun avec sa forme")
    hist_cards(fig, .615, .32)
    band_label(fig, .565, "Les mêmes formes dans le domaine (t, d) de chaque mesure : un histogramme garde sa position t, son dissensus d change avec la mesure")
    ts = np.linspace(0, 1, 1601)
    for i, (key, nm, col) in enumerate(MEAS):
        a = fig.add_axes([.052 + i * .2467, .075, .196, .36])
        lo, up = G.bounds(key, ts)
        ue, le = EXACT[key]
        a.fill_between(ts, lo, up, color=DOM_FILL, lw=0, zorder=1)
        a.plot(ts, up, color=G.CARBON, lw=3.2, ls="-" if ue else (0, (5, 3)), zorder=3)
        a.plot(ts, lo, color=G.CARBON, lw=2.4, ls="-" if le else (0, (5, 3)), zorder=3)
        d = G.dissensus(EX_P, key)
        for j in range(4):
            shape_marker(a, t[j], d[j], j, s=560, fs=14.5)
        a.set_xlim(-.04, 1.04); a.set_ylim(0, 1.1)
        a.set_xticks([0, .5, 1]); a.set_xticklabels(["0", "½", "1"], fontsize=14.5)
        a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "½", "1"] if i == 0 else [], fontsize=14.5)
        a.tick_params(axis="x", pad=11)
        a.grid(color=GRID, zorder=0)
        swatch(a, .03, 1.185, col, s=230, transform=a.transAxes)
        a.text(.085, 1.13, nm, transform=a.transAxes, ha="left", va="bottom", fontsize=20, color=INK, fontfamily=G.DISP)
        a.text(0, 1.035, DOM_SUB[key], transform=a.transAxes, ha="left", va="bottom", fontsize=14.5, color=MUTED)
        a.set_xlabel("t : position", fontsize=14.5, labelpad=1)
        if i == 0:
            a.set_ylabel("d : dissensus", fontsize=15)
    save(fig, "p3_domaines")


# ------------------------------------------------------------------ propositions synthétiques (blocs 6, 7)
TEMPLATES = [([1, 1, 2, 7, 12], .22), ([1, 2, 5, 9, 4], .2), ([2, 4, 10, 4, 2], .12), ([12, 7, 3, 1, 1], .16),
             ([5, 9, 5, 2, 1], .1), ([9, 2, 1, 2, 9], .12), ([4, 4, 4, 4, 4], .08)]


def synth_props(n=60, seed=G.SEED):
    rng = np.random.default_rng(seed)
    alphas = [np.array(a, float) for a, _ in TEMPLATES]
    w = np.array([w for _, w in TEMPLATES]); w /= w.sum()
    out = []
    for _ in range(n):
        k = rng.choice(len(alphas), p=w)
        q = rng.dirichlet(alphas[k] * 1.5)
        nv = rng.integers(60, 400)
        c = rng.multinomial(nv, q)
        out.append(c / c.sum())
    return np.array(out)


ND, NA, ALPHA = 12, 25, .35


class Radii:
    """Résultat du réglage : rayons r_d (To debate) et r_c (To adopt et To reject), plafond r_alpha, et le détail par proposition."""


def radii(P, nd=ND, na=NA, alpha=ALPHA, measure="leik"):
    """Deux rayons depuis deux budgets, pour la règle des trois disques (geom.classify_discs).
    r_d : N_D-ième plus petite distance au pôle To debate.
    r_c : plus petit rayon qui classe N_A propositions en To adopt, r_d fixé. Hors du disque de débat, une proposition
          devient To adopt dès que r_c atteint sa distance ρ_A (si elle est plus près de To adopt que de To reject) ; dans
          le disque de débat il faut en plus y être plus à l'intérieur, soit r_c² > ρ_A² − π_D. Tant que r_d + r_c ≤ 1 les
          disques de débat et de consensus sont disjoints et r_c est la N_A-ième plus petite distance ρ_A hors débat.
    α   : garde-fou. r_c reste sous r_alpha, le premier rayon qui ferait entrer une proposition à plus de α d'opposants
          (g = p1 + p2 côté To adopt, f = p4 + p5 côté To reject)."""
    S = Radii()
    S.W = G.to_screen(G.tmean(P), G.dissensus(P, measure), measure)
    S.rho = G.pole_dist(S.W)                                    # colonnes : To debate, To adopt, To reject
    S.contre, S.pour = P[:, 0] + P[:, 1], P[:, 3] + P[:, 4]
    S.r_d = float(np.sort(S.rho[:, 0])[nd - 1])
    pi_d = np.minimum(S.rho[:, 0] ** 2 - S.r_d ** 2, 0)         # ≤ 0 dans le disque de débat
    S.free = S.rho[:, 0] > S.r_d
    S.c_a = np.where(S.rho[:, 1] <= S.rho[:, 2], np.sqrt(S.rho[:, 1] ** 2 - pi_d), np.inf)
    S.c_r = np.where(S.rho[:, 2] < S.rho[:, 1], np.sqrt(S.rho[:, 2] ** 2 - pi_d), np.inf)
    bad = np.r_[S.c_a[S.contre > alpha], S.c_r[S.pour > alpha]]
    S.r_alpha = float(bad.min()) if len(bad) else np.inf
    cand = np.sort(S.c_a[np.isfinite(S.c_a)])
    S.r_c = float(cand[min(na, len(cand)) - 1])
    S.capped = S.r_c >= S.r_alpha
    if S.capped:
        S.r_c = float(cand[cand < S.r_alpha][-1])
    S.cls = G.classify_discs(S.W, S.r_d, S.r_c)
    S.counts = {k: int((S.cls == k).sum()) for k in ("debate", "adopt", "reject", "uncertain")}
    S.disjoint = S.r_d + S.r_c <= 1
    return S


# ------------------------------------------------------------------ p5 : redressement générique, les quatre écrans
def p5():
    Pg = np.random.default_rng(G.SEED).dirichlet(np.full(5, .6), 4000)   # nuage d'illustration : couverture, pas densité
    tg = G.tmean(Pg)
    fig = plt.figure(figsize=(8.6, 2.4))
    for i, (key, nm, col) in enumerate(MEAS):
        ax = fig.add_axes([.005 + i * .25, .0, .24, .86])
        Wg = G.to_screen(tg, G.dissensus(Pg, key), key)
        Xg = G.xy(Wg)
        ax.scatter(Xg[:, 0], Xg[:, 1], s=4, color=G.CARBON, alpha=.2, lw=0, zorder=2)
        G.draw_frame(ax, labels=False, rail=True, lw=2.4)
        W = G.to_screen(G.tmean(EX_P), G.dissensus(EX_P, key), key)
        X = G.xy(W)
        for j in range(4):
            shape_marker(ax, *X[j], j, s=250, fs=10)
        lab = ax.text(.53, H + .09, nm, ha="center", va="bottom", fontsize=14.5, fontfamily=G.DISP, color=INK)
        ax.set_ylim(-.08, H + .26)
        fig.canvas.draw()
        bb = lab.get_window_extent().transformed(ax.transData.inverted())
        swatch(ax, bb.x0 - .075, (bb.y0 + bb.y1) / 2, col, s=120)
    save(fig, "p5_ecrans")


# ------------------------------------------------------------------ p7 : deux rayons par budgets
def _cut(ax, n, r, col, label, x_lab):
    ax.plot([n + .5, n + .5], [0, .66], color=INK, lw=1.5, zorder=5, solid_capstyle="butt")
    ax.axhline(r, color=INK, lw=2.2, ls=(0, (5, 3)), zorder=5)
    ax.text(x_lab, .93, label, fontsize=14.5, fontweight="bold", va="center", ha="left", color=INK, zorder=6)


def p7():
    P = synth_props()
    S = radii(P)
    plt.rcParams["hatch.linewidth"] = 1.1
    fig = plt.figure(figsize=(8.6, 3.4))
    # (a) distances au pôle To debate, croissantes : le budget N_D fixe r_D
    a = fig.add_axes([.085, .215, .43, .6])
    o = np.argsort(S.rho[:, 0])
    a.bar(np.arange(1, len(o) + 1), S.rho[o, 0], color=[G.DEBATE_FILL if k < ND else G.OFF for k in range(len(o))], width=.82, zorder=3)
    _cut(a, ND, S.r_d, G.DEBATE_TXT, f"$N_D$ = {ND}  ⇒  $r_D$ = {fr(S.r_d)}", 1)
    a.set_xlim(0, len(o) + 1); a.set_ylim(0, 1.02)
    a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "½", "1"], fontsize=12)
    a.set_xticks([1, 20, 40, 60]); a.tick_params(labelsize=12)
    a.set_ylabel("$ρ_D$ : distance à To debate", fontsize=13); a.set_xlabel("propositions, de la plus proche à la plus loin", fontsize=13, labelpad=1)
    a.set_title("Temps de débat", loc="left", fontsize=16, pad=6, fontfamily=G.DISP)
    # (b) hors du disque de débat, distances au pôle To adopt : le budget N_A fixe r_C, α le plafonne
    c = fig.add_axes([.61, .215, .375, .6])
    idx = np.where(S.free)[0]
    idx = idx[np.argsort(S.rho[idx, 1])]
    x = np.arange(1, len(idx) + 1)
    over = S.contre[idx] > ALPHA
    c.bar(x, S.rho[idx, 1], color=[G.ADOPT if S.cls[k] == "adopt" else G.OFF for k in idx], width=.8, zorder=3)
    c.bar(x[over], S.rho[idx[over], 1], color="none", edgecolor=MUTED, hatch="////", lw=0, width=.8, zorder=4)
    _cut(c, NA, S.r_c, G.ADOPT_TXT, f"$N_A$ = {NA}  ⇒  $r_C$ = {fr(S.r_c)}", 1)
    c.add_patch(Rectangle((1, .735), 2.6, .085, fc=G.OFF, ec=MUTED, hatch="////", lw=0, zorder=6))
    c.text(4.3, .775, "plus de α d'opposants", fontsize=12.5, va="center", color=INK, zorder=6)
    c.set_xlim(0, len(idx) + 1); c.set_ylim(0, 1.02)
    c.set_yticks([0, .5, 1]); c.set_yticklabels(["0", "½", "1"], fontsize=12); c.tick_params(labelsize=12)
    c.set_xticks([1, 10, 20, 30, 40])
    c.set_ylabel("$ρ_A$ : distance à To adopt", fontsize=13); c.set_xlabel("propositions hors du disque de débat", fontsize=13, labelpad=1)
    c.set_title("Capacité d'application", loc="left", fontsize=16, pad=6, fontfamily=G.DISP)
    for ax in (a, c):
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    save(fig, "p7_seuils")
    return S.r_d, S.r_c, S.r_alpha, S.counts


FIGS = {"p2": p2, "p3": p3, "p5": p5, "p7": p7}
if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS):
        r = FIGS[k]()
        print("ok", k, r if r is not None else "")
