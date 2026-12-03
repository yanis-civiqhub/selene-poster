"""Figures du poster v2 « triangle des verdicts » (données synthétiques, graine 20261203).

p1 Leik comme transport optimal en 5 étapes · p2 trois familles qui séparent les mesures · p3 quatre domaines (t, d)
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


# ------------------------------------------------------------------ p1 : Leik = transport optimal vers le consensus le plus proche
EX1 = np.array([.10, .20, .15, .30, .25])


def p1():
    p = EX1.copy()
    med = int(np.argmax(np.cumsum(p) >= .5))          # indice 0..4 -> niveau 4
    moves = [(0, 1), (1, 2), (2, 3), (4, 3)]          # transport monotone : 1->2->3->4 et 5->4
    states, costs = [p.copy()], []
    q = p.copy()
    for a, b in moves:
        m = q[a]; q[b] += m; q[a] = 0; states.append(q.copy()); costs.append(m)
    assert med == 3 and abs(sum(costs) - 1.10) < 1e-9 and abs(states[-1][3] - 1) < 1e-9
    fig = plt.figure(figsize=(17.4, 2.27))
    x = np.arange(1, 6)
    titles = ["① histogramme p", "② 1 → 2", "③ 2 → 3", "④ 3 → 4", "⑤ 5 → 4 : consensus δ₄"]
    cum = np.cumsum([0] + costs)
    for s in range(5):
        ax = fig.add_axes([.012 + s * .199, .2, .17, .6])
        cur = states[s]
        if s == 0:
            ax.bar(x, cur, width=.78, color=LK, edgecolor=INK, lw=1.2, zorder=3)
        else:
            a, b = moves[s - 1]
            prev = states[s - 1]
            m = prev[a]
            base = cur.copy(); base[b] -= m
            ax.bar(x, base, width=.78, color=LK, edgecolor=INK, lw=1.2, zorder=3)
            ax.bar([b + 1], [m], bottom=[base[b]], width=.78, color=LK[a], edgecolor=INK, lw=1.2, hatch="///", zorder=3)
            ax.bar([a + 1], [m], width=.78, color="none", edgecolor=MUTED, lw=1.6, ls=(0, (4, 3)), zorder=2)
            ax.annotate("", (b + 1 + (-.3 if b > a else .32), base[b] + m + .08), xytext=(a + 1, m + .04),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.6, mutation_scale=20,
                                        connectionstyle=f"arc3,rad={-.4 if b > a else .4}"), zorder=6)
            ax.text(.02, .97, f"+{fr(m)} × 1 cran", transform=ax.transAxes, ha="left", va="top", fontsize=14.5,
                    fontweight="bold", color=INK)
        for k in range(5):
            if cur[k] > 0:
                ax.text(k + 1, cur[k] + .025, f"{cur[k]*100:.0f}", ha="center", va="bottom", fontsize=13.5,
                        color=INK, fontweight="semibold", zorder=5)
        ax.set_xticks(x); ax.set_xticklabels([str(k) for k in x], fontsize=14)
        ax.set_xlim(.35, 5.65); ax.set_ylim(0, 1.12)
        ax.set_yticks([])
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(length=0)
        ax.set_title(titles[s], loc="left", fontsize=17, pad=8)
        if s == 0:
            ax.annotate("médiane", (4, .42), xytext=(4.0, .68), ha="center", fontsize=14, fontweight="bold",
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=2, mutation_scale=16))
        ax.text(.5, -.17, "coût cumulé " + fr(cum[s]), transform=ax.transAxes, ha="center", va="top", fontsize=15,
                fontweight="bold" if s == 4 else "normal", color=INK if s == 4 else MUTED)
    save(fig, "p1_transport")


# ------------------------------------------------------------------ p2 : trois familles qui séparent les mesures
LW = {"leik": 6.5, "gini": 3, "tw": 3, "vde": 3}
LS = {"leik": "-", "gini": "-", "tw": "-", "vde": (0, (4, 2))}
Z = {"leik": 2, "gini": 4, "tw": 4, "vde": 5}


def p2():
    fams = [("① Une minorité à l'autre bout", "p = (ε, 0, 0, 0, 1−ε)", lambda e: [e, 0, 0, 0, 1 - e], np.linspace(0, .5, 101), "ε"),
            ("② Une minorité voisine", "p = (0, 0, 0, ε, 1−ε)", lambda e: [0, 0, 0, e, 1 - e], np.linspace(0, .5, 101), "ε"),
            ("③ Deux camps qui s'écartent", "50 % / 50 % à g crans d'écart", None, np.array([1, 2, 3, 4]), "g")]
    fig = plt.figure(figsize=(8.6, 4.9))
    pos = [[.09, .63, .38, .25], [.6, .63, .38, .25], [.09, .1, .38, .25]]
    for i, (ti, sub, fam, xs, xl) in enumerate(fams):
        a = fig.add_axes(pos[i])
        for key, nm, col in MEAS:
            if fam is None:
                ys = []
                for g_ in xs:
                    q = np.zeros(5); q[2 - g_ // 2] = q[2 - g_ // 2 + g_] = .5
                    ys.append(float(G.dissensus(q, key)[0]))
                a.plot(xs, ys, color=col, lw=LW[key], ls=LS[key], marker="o", ms=8 if key != "leik" else 13, label=nm, zorder=Z[key])
            else:
                ys = [float(G.dissensus(np.array(fam(e), float), key)[0]) for e in xs]
                a.plot(xs, ys, color=col, lw=LW[key], ls=LS[key], label=nm, zorder=Z[key])
        if i == 1:
            a.set_ylim(0, .3); a.set_yticks([0, .1, .2, .3]); a.set_yticklabels(["0", "0,1", "0,2", "0,3"], fontsize=13)
        else:
            a.set_ylim(0, 1.04); a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "½", "1"], fontsize=13)
        if fam is None:
            a.set_xticks(xs); a.set_xlim(.8, 4.2)
        else:
            a.set_xlim(0, .5); a.set_xticks([0, .1, .25, .5]); a.set_xticklabels(["0", "0,1", "¼", "½"], fontsize=13)
        a.set_xlabel(xl, fontsize=15, labelpad=1)
        a.grid(color=GRID, zorder=0)
        a.set_title(ti, loc="left", fontsize=15.5, pad=28)
        a.text(0, 1.03, sub, transform=a.transAxes, ha="left", va="bottom", fontsize=13, color=MUTED)
        if i == 1:
            a.annotate("ε = 10 % : Gini 0,09 · Leik 0,05", (.1, .09), xytext=(.015, .262), fontsize=12.5,
                       arrowprops=dict(arrowstyle="-", color=MUTED, lw=1.2))
        if i == 0:
            a.set_ylabel("d", fontsize=15)
            a.annotate("ε = 10 % : T–W 0,47 · Gini 0,36\nLeik = vdE = 2ε = 0,20", (.1, .47), xytext=(.19, .05), fontsize=12.5,
                       arrowprops=dict(arrowstyle="-", color=MUTED, lw=1.2), linespacing=1.2)
        if i == 2:
            a.set_ylabel("d", fontsize=15)
            a.annotate("voisins : vdE 0,125 ; Leik = Gini", (1, .125), xytext=(1.45, .05), fontsize=12.5,
                       arrowprops=dict(arrowstyle="-", color=MUTED, lw=1.2))
    h, l = a.get_legend_handles_labels()
    fig.legend(h, l, loc="center", bbox_to_anchor=(.79, .26), frameon=False, fontsize=15, handlelength=1.8, labelspacing=.7)
    save(fig, "p2_familles")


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
        ax.set_title(f"{num}  {nm}", loc="left", fontsize=fs, pad=8)


# ------------------------------------------------------------------ p3 : quatre domaines (t, d)
DOM_SUB = {"leik": "triangle, encoches de ¼", "gini": "cloche 4t(1−t), arches de ¼",
           "tw": "cloche d'entropie H(t)", "vde": "triangle, encoches de ⅛"}
EXACT = {"leik": (True, True), "gini": (True, True), "tw": (True, False), "vde": (False, False)}


def p3():
    t = G.tmean(EX_P)
    fig = plt.figure(figsize=(17.4, 5.38))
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
        a.set_title(nm, loc="left", fontsize=20, pad=32, color=INK)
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


ND, NA, ALPHA = 8, 12, .25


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
    fig = plt.figure(figsize=(8.6, 2.1))
    for i, (key, nm, col) in enumerate(MEAS):
        ax = fig.add_axes([.005 + i * .25, .0, .24, .86])
        Wg = G.to_screen(tg, G.dissensus(Pg, key), key)
        Xg = G.xy(Wg)
        ax.scatter(Xg[:, 0], Xg[:, 1], s=4, color="#9A9A9A", alpha=.55, lw=0, zorder=2)
        G.draw_frame(ax, labels=False, rail=True, lw=2.4)
        W = G.to_screen(G.tmean(EX_P), G.dissensus(EX_P, key), key)
        X = G.xy(W)
        for j in range(4):
            num_marker(ax, *X[j], EXAMPLES[j][0], s=200, fs=9.5, color=col)
        ax.text(.5, H + .09, nm, ha="center", va="bottom", fontsize=14, fontweight="bold", color=INK)
        ax.set_ylim(-.08, H + .26)
    save(fig, "p5_ecrans")


# ------------------------------------------------------------------ p7 : seuils par budgets
def p7():
    P = synth_props()
    tau, delta, W, wd, e, contre, pour, elig, cls = thresholds(P)
    fig = plt.figure(figsize=(8.6, 2.32))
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
    a.set_title("① temps de débat", loc="left", fontsize=15.5, pad=6)
    c = fig.add_axes([.665, .21, .32, .6])
    es = np.sort(e[elig])[::-1]
    c.bar(np.arange(1, len(es) + 1), es, color=[G.ADOPT if v >= delta else "#C9C9C9" for v in es], width=.8, zorder=3)
    c.axvline(NA + .5, color=G.ADOPT_TXT, lw=2, zorder=4)
    c.axhline(delta, color=INK, lw=2.2, ls=(0, (5, 3)), zorder=4)
    c.text(NA + 1, delta + .05, f"$N_A$ = {NA}\n⇒ δ = {fr(delta)}", fontsize=13.5, fontweight="bold", va="bottom", linespacing=1.15)
    c.set_xlim(0, len(es) + 1); c.set_ylim(0, 1)
    c.set_yticks([0, .5, 1]); c.set_yticklabels(["0", "½", "1"], fontsize=12); c.tick_params(labelsize=12)
    c.set_xlabel("éligibles (g ≤ α), par e", fontsize=13, labelpad=1)
    c.set_title("② capacité d'application", loc="left", fontsize=15.5, pad=6)
    for ax in (a, c):
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    save(fig, "p7_seuils")
    return tau, delta, {k: int((cls == k).sum()) for k in ("debate", "adopt", "reject", "indifferent")}


FIGS = {"p1": p1, "p2": p2, "p3": p3, "p5": p5, "p7": p7}
if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS):
        r = FIGS[k]()
        print("ok", k, r if r is not None else "")
