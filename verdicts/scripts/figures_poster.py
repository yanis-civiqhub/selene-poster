"""Figures du poster v2 « triangle des verdicts » (données synthétiques, graine 20261203).

p2 quatre mesures sur six distributions · p3 quatre domaines (t, d)
p5 redressement générique sur les quatre écrans · p7 seuils par budgets (données synthétiques). Taille de police pensée pour l'affichage : une figure d'une colonne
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
from matplotlib.patches import Polygon, Rectangle  # noqa: E402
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


MEAS = [("leik", "Leik", LEIK_C), ("gini", "Gini", G.GINI_C), ("tw", "Tastle–Wierman", "#C08A10"), ("vde", "van der Eijk", "#6E8B3D")]


# ------------------------------------------------------------------ p2 : quatre mesures de dissensus, six distributions
MESURES = [("Leik", G.leik_d, LEIK_C), ("Gini", G.gini_d, G.GINI_C),
           ("Tastle–Wierman", G.tw_d, "#C08A10"), ("van der Eijk", lambda p: G.dissensus(p, "vde")[0], "#6E8B3D")]
DIST6 = [("Uniforme", [20, 20, 20, 20, 20]), ("Centre + extrêmes", [25, 0, 50, 0, 25]), ("Clivage 2–4", [0, 50, 0, 50, 0]),
         ("Neutre + pour", [0, 0, 50, 20, 30]), ("Voisins 3–4", [0, 0, 50, 50, 0]), ("10 % à 4, 90 % à 5", [0, 0, 0, 10, 90])]


def p2():
    fig = plt.figure(figsize=(8.6, 4.1))
    for m, (nm, _, col) in enumerate(MESURES):
        fig.patches.append(Rectangle((.03 + m * .245, .948), .022, .036, transform=fig.transFigure, color=col, figure=fig))
        fig.text(.058 + m * .245, .966, nm, ha="left", va="center", fontsize=14.5, fontweight="bold")
    for j, (nm, pct) in enumerate(DIST6):
        r, c = divmod(j, 3)
        x0, y0 = .03 + c * .33, .455 - r * .455
        p = np.array(pct, float) / 100
        ax = fig.add_axes([x0, y0 + .27, .29, .095])
        bars(ax, p, w=.86)
        ax.set_xticks([]); ax.set_ylim(0, 1)
        ax.set_title(nm, fontsize=15, loc="left", pad=4, fontweight="bold", fontfamily=G.DISP)
        bx = fig.add_axes([x0, y0, .29, .26])
        vals = [float(f(p)) for _, f, _ in MESURES]
        ys = np.arange(4)[::-1]
        bx.barh(ys, vals, color=[mc for *_, mc in MESURES], height=.72, edgecolor="white", lw=1)
        for y, v in zip(ys, vals):
            if v > .7:
                bx.text(v - .03, y, fr(v), ha="right", va="center", fontsize=13, fontweight="bold", color="white")
            else:
                bx.text(v + .03, y, fr(v), ha="left", va="center", fontsize=13, fontweight="bold", color=INK)
        bx.set_xlim(0, 1); bx.set_ylim(-.6, 3.6)
        bx.set_yticks([]); bx.set_xticks([0, .5, 1]); bx.set_xticklabels([])
        bx.grid(axis="x", color=GRID, zorder=0)
        for s in ("top", "right", "left"):
            bx.spines[s].set_visible(False)
    save(fig, "p2_mesures")


# ------------------------------------------------------------------ quatre histogrammes de référence (p3, p5)
EXAMPLES = [("①", "Unanimité : adopter", [0, 0, 0, 0, 100]),
            ("②", "Consensus : rejet tiède", [10, 60, 20, 8, 2]),
            ("③", "Dissensus : deux camps", [45, 5, 0, 5, 45]),
            ("④", "Dissensus : uniforme", [20, 20, 20, 20, 20])]
EX_P = np.array([e[2] for e in EXAMPLES], float) / 100


def num_marker(ax, x, y, num, s=420, fs=13.5, color=INK, z=8):
    ax.scatter([x], [y], s=s, color=color, edgecolor="white", lw=1.8, zorder=z, clip_on=False)
    ax.text(x, y, num, ha="center", va="center", fontsize=fs, fontweight="bold", color="white", zorder=z + 1)


def mini_hists(fig, y0, h, x0=.035, step=.245, w=.2, fs=17):
    for j, (num, nm, pct) in enumerate(EXAMPLES):
        ax = fig.add_axes([x0 + j * step, y0, w, h])
        p = np.array(pct, float) / 100
        bars(ax, p, w=.82)
        ax.set_ylim(0, 1.4)
        ax.set_xticks([])
        for k in range(5):
            ax.text(k + 1, p[k] + .03, f"{pct[k]}", ha="center", va="bottom", fontsize=14, color=INK)
        ax.set_title(f"{num}  {nm}", loc="left", fontsize=fs, pad=8, fontfamily=G.DISP)


# ------------------------------------------------------------------ p3 : quatre domaines (t, d)
DOM_SUB = {"leik": "triangle, encoches de ¼", "gini": "cloche 4t(1−t), arches de ¼",
           "tw": "cloche d'entropie H(t)", "vde": "triangle, encoches de ⅛"}
EXACT = {"leik": (True, True), "gini": (True, True), "tw": (True, False), "vde": (False, False)}


def p3():
    t = G.tmean(EX_P)
    fig = plt.figure(figsize=(17.4, 7.0))
    mini_hists(fig, .8, .13, fs=18)
    ts = np.linspace(0, 1, 1601)
    for i, (key, nm, col) in enumerate(MEAS):
        a = fig.add_axes([.045 + i * .245, .09, .215, .56])
        lo, up = G.bounds(key, ts)
        ue, le = EXACT[key]
        a.fill_between(ts, lo, up, color=col, alpha=.17, lw=0, zorder=1)
        a.plot(ts, up, color=col, lw=3.4, ls="-" if ue else (0, (5, 3)), zorder=3)
        a.plot(ts, lo, color=col, lw=2.6, ls="-" if le else (0, (5, 3)), zorder=3)
        d = G.dissensus(EX_P, key)
        for j in range(4):
            num_marker(a, t[j], d[j], EXAMPLES[j][0], s=520, fs=15)
        a.set_xlim(-.03, 1.03); a.set_ylim(0, 1.08)
        a.set_xticks([0, .5, 1]); a.set_xticklabels(["0", "½", "1"], fontsize=15)
        a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "½", "1"] if i == 0 else [], fontsize=15)
        a.grid(color=GRID, zorder=0)
        a.set_title(nm, loc="left", fontsize=21, pad=32, color=INK, fontfamily=G.DISP)
        a.text(0, 1.03, DOM_SUB[key], transform=a.transAxes, ha="left", va="bottom", fontsize=15.5, color=MUTED)
        a.set_xlabel("t : position", fontsize=15.5, labelpad=2)
        if i == 0:
            a.set_ylabel("d : dissensus", fontsize=16)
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


def thresholds(P, nd=ND, na=NA, alpha=ALPHA, measure="leik"):
    """τ : N_D-ième plus grand w_D ; δ : N_A-ième plus grand e parmi {w_D < τ, contre ≤ α, e > 0}."""
    W = G.to_screen(G.tmean(P), G.dissensus(P, measure), measure)
    wd, e = W[:, 1], W[:, 2] - W[:, 0]
    contre, pour = P[:, 0] + P[:, 1], P[:, 3] + P[:, 4]
    tau = np.sort(wd)[::-1][nd - 1]
    elig = (wd < tau) & (contre <= alpha) & (e > 0)
    es = np.sort(e[elig])[::-1]
    delta = es[min(na, len(es)) - 1]
    cls = np.where(wd >= tau, "debate",
                   np.where((e >= delta) & (contre <= alpha), "adopt",
                            np.where((e <= -delta) & (pour <= alpha), "reject", "indifferent")))
    return tau, delta, W, wd, e, contre, pour, elig, cls


# ------------------------------------------------------------------ p5 : redressement générique, les quatre écrans
def p5():
    Pg = np.random.default_rng(G.SEED).dirichlet(np.full(5, .6), 4000)   # nuage d'illustration : couverture, pas densité
    tg = G.tmean(Pg)
    fig = plt.figure(figsize=(8.6, 2.4))
    for i, (key, nm, col) in enumerate(MEAS):
        ax = fig.add_axes([.005 + i * .25, .0, .24, .86])
        Wg = G.to_screen(tg, G.dissensus(Pg, key), key)
        Xg = G.xy(Wg)
        ax.scatter(Xg[:, 0], Xg[:, 1], s=4, color="#9A9A9A", alpha=.55, lw=0, zorder=2)
        G.draw_frame(ax, labels=False, rail=True, lw=2.4)
        W = G.to_screen(G.tmean(EX_P), G.dissensus(EX_P, key), key)
        X = G.xy(W)
        for j in range(4):
            num_marker(ax, *X[j], EXAMPLES[j][0], s=230, fs=10, color=col)
        ax.text(.5, H + .09, nm, ha="center", va="bottom", fontsize=14.5, fontweight="bold", fontfamily=G.DISP, color=INK)
        ax.set_ylim(-.08, H + .26)
    save(fig, "p5_ecrans")


# ------------------------------------------------------------------ p7 : seuils par budgets
def p7():
    P = synth_props()
    tau, delta, W, wd, e, contre, pour, elig, cls = thresholds(P)
    fig = plt.figure(figsize=(8.6, 4.3))
    a = fig.add_axes([.085, .21, .5, .6])
    o = np.argsort(wd)[::-1]
    a.bar(np.arange(1, len(o) + 1), wd[o], color=[G.DEBATE_FILL if wd[k] >= tau else "#C9C9C9" for k in o], width=.82, zorder=3)
    a.axhline(tau, color=INK, lw=2.2, ls=(0, (5, 3)), zorder=4)
    a.axvline(ND + .5, color=G.DEBATE_TXT, lw=2, zorder=4)
    a.text(ND + 1.5, tau + .05, f"$N_D$ = {ND}  ⇒  τ = {fr(tau)}", fontsize=14, fontweight="bold", va="bottom")
    a.set_xlim(0, len(o) + 1); a.set_ylim(0, 1)
    a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "½", "1"], fontsize=12)
    a.set_xticks([1, 20, 40, 60]); a.tick_params(labelsize=12)
    a.set_ylabel("$w_D$", fontsize=15); a.set_xlabel("propositions, par $w_D$ décroissant", fontsize=13, labelpad=1)
    a.set_title("① temps de débat", loc="left", fontsize=16, pad=6, fontfamily=G.DISP)
    c = fig.add_axes([.665, .21, .32, .6])
    es = np.sort(e[elig])[::-1]
    c.bar(np.arange(1, len(es) + 1), es, color=[G.ADOPT if v >= delta else "#C9C9C9" for v in es], width=.8, zorder=3)
    c.axvline(NA + .5, color=G.ADOPT_TXT, lw=2, zorder=4)
    c.axhline(delta, color=INK, lw=2.2, ls=(0, (5, 3)), zorder=4)
    c.text(len(es) * .42, .8, f"$N_A$ = {NA}  ⇒  δ = {fr(delta)}", fontsize=13.5, fontweight="bold", va="bottom", ha="center")
    c.set_xlim(0, len(es) + 1); c.set_ylim(0, 1)
    c.set_yticks([0, .5, 1]); c.set_yticklabels(["0", "½", "1"], fontsize=12); c.tick_params(labelsize=12)
    c.set_xlabel("éligibles (g ≤ α), par e", fontsize=13, labelpad=1)
    c.set_title("② capacité d'application", loc="left", fontsize=16, pad=6, fontfamily=G.DISP)
    for ax in (a, c):
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    save(fig, "p7_seuils")
    return tau, delta, {k: int((cls == k).sum()) for k in ("debate", "adopt", "reject", "indifferent")}


FIGS = {"p2": p2, "p3": p3, "p5": p5, "p7": p7}
if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS):
        r = FIGS[k]()
        print("ok", k, r if r is not None else "")
