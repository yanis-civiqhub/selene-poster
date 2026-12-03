"""Figures du poster v2 « triangle des verdicts » (données synthétiques, graine 20261203).

p1 transport ordinal · p2 Leik et Gini par seuil · p3 quatre histogrammes placés en (t, d) et sur l'écran · p4 les mêmes sur les quatre écrans
p5 halos bayésiens · p6 auto-configuration. Taille de police pensée pour l'affichage : une figure d'une colonne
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


# ------------------------------------------------------------------ p1 : le transport ordinal
def p1():
    p = np.array([.10, .20, .15, .30, .25])
    F = np.cumsum(p)[:-1]
    med = int(np.argmax(np.cumsum(p) >= .5)) + 1
    u = (np.arange(1, 5) >= med).astype(float)
    gap = np.abs(F - u)
    mean_steps = float((p * np.abs(np.arange(1, 6) - med)).sum())
    fig = plt.figure(figsize=(8.6, 3.62))
    a = fig.add_axes([.02, .20, .46, .60])
    b = fig.add_axes([.58, .20, .40, .60])
    bars(a, p)
    a.set_ylim(0, .42)
    for k in range(5):
        a.text(k + 1, p[k] + .015, f"{p[k]*100:.0f}", ha="center", va="bottom", fontsize=13.5, fontweight="semibold")
        a.text(k + 1, -.04, f"{abs(k+1-med)}", ha="center", va="top", fontsize=19, fontweight="bold",
               color=INK if abs(k + 1 - med) else MUTED, clip_on=False)
    a.annotate("médiane", (med, .37), xytext=(med, .415), ha="center", fontsize=13.5, color=INK,
               arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
    a.set_xticks([])
    a.text(3, -.155, "moyenne = " + f"{mean_steps:.2f}".replace(".", ",") + " cran", ha="center", va="top", fontsize=16,
           color=INK, fontweight="bold", clip_on=False)
    a.set_title("① crans jusqu'à la médiane", loc="left", pad=20, fontsize=17)
    c = np.arange(1, 5)
    b.bar(c, F, width=.72, color="#D9DDE3", edgecolor=INK, lw=1.2, zorder=2, label="$F_c$")
    for i_ in range(4):
        lo, hi = sorted([F[i_], u[i_]])
        b.bar(c[i_], hi - lo, bottom=lo, width=.72, color="#5E6674", edgecolor=INK, lw=1.2, zorder=3, label="écart" if i_ == 0 else None)
        b.text(c[i_], (lo + hi) / 2, f"{gap[i_]:.2f}".replace(".", ","), ha="center", va="center", fontsize=13,
               fontweight="bold", color="white", zorder=5, rotation=0 if hi - lo > .12 else 0)
        b.plot([c[i_] - .43, c[i_] + .43], [u[i_], u[i_]], color=INK, lw=3, ls=(0, (4, 2)), zorder=6,
               label="unanimité" if i_ == 0 else None)
    b.set_xlim(.4, 4.6); b.set_ylim(0, 1.02)
    b.set_xticks(c); b.set_xticklabels([f"{k}|{k+1}" for k in c], fontsize=13)
    b.set_yticks([0, .5, 1]); b.set_yticklabels(["0", "½", "1"], fontsize=13)
    b.grid(axis="y", color=GRID, zorder=0)
    b.set_title("② les cumulées $F_c$", loc="left", pad=20, fontsize=17)
    b.text(.45, .93, "Σ écarts = " + f"{gap.sum():.2f}".replace(".", ","), ha="left", va="center", fontsize=16, fontweight="bold", zorder=8)
    b.legend(loc="upper center", bbox_to_anchor=(.5, -.13), frameon=False, ncol=3, fontsize=12.5, handlelength=1.3, columnspacing=1.0)
    save(fig, "p1_transport")


# ------------------------------------------------------------------ p2 : Leik et Gini seuil par seuil
def p2():
    F = np.linspace(0, 1, 401)
    ex = [("Large accord", [0, 0, .1, .3, .6]), ("10 % de dissidents", [.1, 0, 0, 0, .9]),
          ("Majorité nette", [.05, .1, .15, .3, .4]), ("Deux camps", [.45, 0, .1, 0, .45])]
    fig = plt.figure(figsize=(8.6, 5.15))
    gs = fig.add_gridspec(3, 4, height_ratios=[2.3, .85, .8], hspace=.42, wspace=.18, left=.08, right=.99, top=.95)
    a = fig.add_axes([.11, .585, .86, .335])
    a.plot(F, 2 * np.minimum(F, 1 - F), color=LEIK_C, lw=4, label="Leik  φ = 2·min(F, 1−F)")
    a.plot(F, 4 * F * (1 - F), color=G.GINI_C, lw=4, label="Gini  φ = 4·F·(1−F)")
    a.fill_between(F, 2 * np.minimum(F, 1 - F), 4 * F * (1 - F), color=G.GINI_C, alpha=.12, lw=0)
    for x0 in (.1, .25):
        yl, yg = 2 * min(x0, 1 - x0), 4 * x0 * (1 - x0)
        a.plot([x0, x0], [0, yg], color=MUTED, lw=1.2, ls=":")
        a.scatter([x0, x0], [yl, yg], s=90, color=[LEIK_C, G.GINI_C], zorder=5, edgecolor="white", lw=1.5)
    a.annotate("10 % en désaccord\nLeik : 20 %   Gini : 36 %", (.1, .36), xytext=(.31, .17), fontsize=15.5, fontweight="semibold",
               arrowprops=dict(arrowstyle="-", color=MUTED), va="center")
    a.set_xlim(0, 1); a.set_ylim(0, 1.05)
    a.set_xticks([0, .25, .5, .75, 1]); a.set_xticklabels(["0", "¼", "½", "¾", "1"])
    a.set_xlabel("F : part des votes de l'autre côté du seuil", fontsize=15, labelpad=3)
    a.set_ylabel("désaccord retenu φ(F)")
    a.grid(color=GRID, zorder=0)
    a.legend(loc="lower left", frameon=False, bbox_to_anchor=(-.02, 1.0), ncol=2, fontsize=15.5, handlelength=1.6, columnspacing=1.6)
    for j, (nm, p) in enumerate(ex):
        p = np.array(p, float)
        ax = fig.add_axes([.11 + j * .225, .283, .2, .108])
        bars(ax, p, w=.9)
        ax.set_xticks([])
        ax.set_ylim(0, .95)
        ax.set_title(nm, fontsize=14.5, loc="center", pad=6, fontweight="semibold")
        Fc = np.cumsum(p)[:-1]
        dl, dg = G.leik_d(p), G.gini_d(p)
        bx = fig.add_axes([.11 + j * .225, .085, .2, .16])
        bx.barh([1, 0], [dl, dg], color=[LEIK_C, G.GINI_C], height=.7, edgecolor=INK, lw=1)
        bx.set_xlim(0, 1.0); bx.set_ylim(-.6, 1.6)
        bx.set_yticks([]); bx.set_xticks([0, 1]); bx.set_xticklabels(["0", "1"])
        for y, v in ((1, dl), (0, dg)):
            if v > .72:
                bx.text(v - .04, y, f"{v:.2f}".replace(".", ","), va="center", ha="right", fontsize=15.5, fontweight="bold", color="white")
            else:
                bx.text(v + .04, y, f"{v:.2f}".replace(".", ","), va="center", ha="left", fontsize=15.5, fontweight="bold", color=INK)
        for s in ("top", "right", "left"):
            bx.spines[s].set_visible(False)
        if j == 0:
            bx.set_yticks([1, 0]); bx.set_yticklabels(["Leik", "Gini"], fontsize=13)
            bx.tick_params(axis="y", length=0)
    save(fig, "p2_leik_gini")


# ------------------------------------------------------------------ quatre histogrammes de référence (p3, p4)
# Placés à la main, pas tirés : la répartition réelle des propositions dépend de la population de questions,
# et un tirage uniforme sur le simplexe ne produit presque jamais de consensus (P(un niveau >= 80 %) = 0,8 %).
EXAMPLES = [("①", "Consensus : adopter", [2, 3, 5, 25, 65]),
            ("②", "Consensus : rejet tiède", [10, 60, 20, 8, 2]),
            ("③", "Dissensus : deux camps", [45, 5, 0, 5, 45]),
            ("④", "Dissensus : uniforme", [20, 20, 20, 20, 20])]
EX_P = np.array([e[2] for e in EXAMPLES], float) / 100
TAU, DELTA = .40, .15
VNAMES = {0: "debate", 1: "adopt", 2: "reject", 3: "indifferent"}


def marker(ax, x, y, num, fill, s=620, fs=15, z=9, hollow=False):
    if hollow:
        ax.scatter([x], [y], s=s, facecolor="white", edgecolor=MUTED, lw=2.4, zorder=z)
        ax.text(x, y, num, ha="center", va="center", fontsize=fs, fontweight="bold", color=MUTED, zorder=z + 1)
    else:
        ax.scatter([x], [y], s=s, color=fill, edgecolor="white", lw=2.0, zorder=z)
        light = fill in (G.INDIFF, G.UNCERTAIN, "#E3DEDE")
        ax.text(x, y, num, ha="center", va="center", fontsize=fs, fontweight="bold", color=INK if light else "white", zorder=z + 1)


def tau_line(ax, lw=2.2):
    q1, q2 = G.xy(np.array([0, TAU, 1 - TAU])), G.xy(np.array([1 - TAU, TAU, 0]))
    ax.plot([q1[0], q2[0]], [q1[1], q2[1]], color=INK, lw=lw, ls=(0, (5, 3)), zorder=7)
    return q1, q2


def mini_hists(fig, y0, h, x0=.035, step=.245, w=.2):
    for j, (num, nm, pct) in enumerate(EXAMPLES):
        ax = fig.add_axes([x0 + j * step, y0, w, h])
        p = np.array(pct, float) / 100
        bars(ax, p, w=.82)
        ax.set_ylim(0, .8)
        ax.set_xticks([])
        for k in range(5):
            ax.text(k + 1, p[k] + .03, f"{pct[k]}", ha="center", va="bottom", fontsize=13, color=INK)
        ax.set_title(f"{num}  {nm}", loc="left", fontsize=17, pad=8)


# ------------------------------------------------------------------ p3 : quatre histogrammes, quatre places
def p3():
    t, dL, dG = G.tmean(EX_P), G.leik_d(EX_P), G.gini_d(EX_P)
    Wl, Wb = G.leik_w(EX_P), G.B_w(EX_P)
    code = G.classify_code(Wb, TAU, DELTA)
    fig = plt.figure(figsize=(17.4, 4.85))
    mini_hists(fig, .75, .15)
    # (t, d) : bords exacts, aucune densité
    a = fig.add_axes([.055, .1, .40, .5])
    xs = np.linspace(0, 1, 801)
    a.plot(xs, 2 * np.minimum(xs, 1 - xs), color=LEIK_C, lw=3.2, zorder=4, label="Leik (point foncé) : bord haut 2·min(t, 1−t)")
    a.plot(xs, 4 * xs * (1 - xs), color=G.GINI_C, lw=2.6, ls=(0, (6, 3)), zorder=4, label="Gini (point clair) : bord haut 4t(1−t)")
    for k in range(4):
        tri = [(k / 4, 0), ((2 * k + 1) / 8, .25), ((k + 1) / 4, 0)]
        a.add_patch(Polygon(tri, closed=True, fc="white", ec=MUTED, hatch="////", lw=1.0, zorder=3))
    off = {0: (-.055, 0), 1: (-.055, 0), 2: (.0, .13), 3: (-.06, 0)}
    for j in range(4):
        a.plot([t[j], t[j]], [dL[j], dG[j]], color=G.GINI_C, lw=2.4, zorder=5)
        a.scatter([t[j]], [dG[j]], s=150, color=G.GINI_C, edgecolor="white", lw=1.5, zorder=6)
        a.scatter([t[j]], [dL[j]], s=150, color=LEIK_C, edgecolor="white", lw=1.5, zorder=6)
        dx, dy = off[j]
        a.text(t[j] + dx, dL[j] + dy, EXAMPLES[j][0], ha="center", va="center", fontsize=17, fontweight="bold", color=INK, zorder=7)
    a.set_xlim(0, 1); a.set_ylim(0, 1.16)
    a.set_xticks([0, .25, .5, .75, 1]); a.set_xticklabels(["0", "¼", "½", "¾", "1"])
    a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", "½", "1"])
    a.set_xlabel("position moyenne t", fontsize=15)
    a.set_ylabel("dispersion d", fontsize=15)
    a.grid(color=GRID, zorder=0)
    a.legend(loc="lower left", bbox_to_anchor=(-.01, 1.0), frameon=False, ncol=2, fontsize=13.5, handlelength=2.0, columnspacing=1.2)
    # écran : Leik brut (creux) -> B (plein, couleur du verdict)
    b = fig.add_axes([.50, .0, .50, .67])
    G.draw_frame(b, labels=True, rail=True, lw=2.4, fs=16, lab_y=-.05)
    q1, q2 = tau_line(b)
    b.text(q1[0] + .03, q1[1], "τ = 0,40", ha="left", va="center", fontsize=13.5, fontweight="bold", color=INK)
    Xl, Xb = G.xy(Wl), G.xy(Wb)
    for j in range(4):
        moved = np.hypot(*(Xb[j] - Xl[j])) > .08
        if moved:
            marker(b, *Xl[j], EXAMPLES[j][0], None, s=380, fs=12, hollow=True)
            b.annotate("", Xb[j], xytext=Xl[j], arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=2.2, shrinkA=11, shrinkB=14,
                                                                 mutation_scale=22), zorder=8)
        marker(b, *Xb[j], EXAMPLES[j][0], G.VCOL[VNAMES[int(code[j])]])
    b.set_xlim(-.1, 1.45); b.set_ylim(-.14, H + .1)
    b.text(1.45, H - .02, "creux : Leik brut\nplein : B, couleur\ndu verdict",
           ha="right", va="top", fontsize=13, color=MUTED, linespacing=1.3)
    save(fig, "p3_exemples")


# ------------------------------------------------------------------ p4 : les mêmes quatre histogrammes sur chaque écran
def p4():
    panels = [("Gini par seuils", G.gini_w(EX_P), False, "② bascule en To debate"),
              ("Leik brut", G.leik_w(EX_P), True, "4 encoches inatteignables"),
              ("A · camps", G.A_w(EX_P), False, "4 et 5 confondus : ① à 0,88"),
              ("B · Leik redressé", G.B_w(EX_P), False, "① collé au sommet : 0,99")]
    fig, axes = plt.subplots(1, 4, figsize=(17.4, 3.55), gridspec_kw=dict(wspace=.0))
    for ax, (nm, W, nt, note) in zip(axes, panels):
        if nt:
            for k in range(4):
                a_, b_, c_ = [G.xy(G.w_of_td(x, y)) for x, y in ((k / 4, 0), ((2 * k + 1) / 8, .25), ((k + 1) / 4, 0))]
                ax.add_patch(Polygon([a_, b_, c_], closed=True, fc="white", ec=MUTED, hatch="////", lw=1, zorder=4))
        G.draw_frame(ax, labels=False, rail=True, lw=2.4)
        ax.text(G.V_D[0], G.V_D[1] + .075, "To debate", ha="center", va="bottom", color=G.DEBATE_TXT, fontsize=13.5, fontweight="bold")
        ax.text(G.V_A[0] + .02, -.075, "To adopt", ha="right", va="top", color=G.ADOPT_TXT, fontsize=12.5, fontweight="bold")
        ax.text(G.V_R[0] - .02, -.075, "To reject", ha="left", va="top", color=G.REJECT_TXT, fontsize=12.5, fontweight="bold")
        tau_line(ax)
        code = G.classify_code(W, TAU, DELTA)
        X = G.xy(W)
        for j in range(4):
            marker(ax, *X[j], EXAMPLES[j][0], G.VCOL[VNAMES[int(code[j])]], s=400, fs=12.5)
        ax.text(-.04, H + .36, nm, ha="left", va="bottom", fontsize=19, fontweight="bold")
        ax.text(-.04, H + .27, note, ha="left", va="center", fontsize=14, color=INK)
        ax.set_xlim(-.06, 1.08); ax.set_ylim(-.15, H + .48)
    save(fig, "p4_exemples_ecrans")


# ------------------------------------------------------------------ p5 : halos bayésiens et erreur vs n
def p5():
    tau, delta, conf = .40, .15, .80
    cases = [("n = 15", np.array([1, 1, 3, 6, 4])), ("n = 60", np.array([3, 6, 12, 24, 15]))]
    names = {0: "debate", 1: "adopt", 2: "reject", 3: "indifferent"}
    fig = plt.figure(figsize=(8.6, 4.8))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.55, 1.0], hspace=.34, wspace=.0, left=.1, right=.99, top=.975, bottom=.115)
    for j_, (ttl, c) in enumerate(cases):
        ax = fig.add_subplot(gs[0, j_])
        post = RNG.dirichlet(c + .5, 20000)
        Wp = G.A_w(post)
        code = G.classify_code(Wp, tau, delta)
        w0 = G.A_w(c / c.sum())
        v0 = int(G.classify_code(w0, tau, delta))
        cert = (code == v0).mean()
        X = G.xy(Wp[:700])
        ax.scatter(X[:, 0], X[:, 1], s=26, c=[G.VCOL[names[k]] for k in code[:700]], alpha=.6, lw=0, zorder=3)
        ax.plot([G.V_R[0], G.V_A[0], G.V_D[0], G.V_R[0]], [G.V_R[1], G.V_A[1], G.V_D[1], G.V_R[1]], color=INK, lw=2.4, zorder=5)
        q1, q2 = G.xy(np.array([0, tau, 1 - tau])), G.xy(np.array([1 - tau, tau, 0]))
        ax.plot([q1[0], q2[0]], [q1[1], q2[1]], color=INK, lw=2.2, ls=(0, (5, 3)), zorder=7)
        ax.text(q2[0] - .03, q2[1], "τ = 0,40", ha="right", va="center", fontsize=12.5, fontweight="bold", color=INK)
        ax.scatter(*G.xy(w0), s=230, color="white", edgecolor=INK, lw=2.8, zorder=9)
        def lab(txt, xy, off, ha, col, fs):
            ax.annotate(txt, xy, xytext=off, textcoords="offset points", ha=ha, va="top" if off[1] < 0 else "bottom",
                        color=col, fontsize=fs, fontweight="bold", annotation_clip=False)
        lab("To debate", (G.V_D[0], G.V_D[1]), (0, 5), "center", G.DEBATE_TXT, 12.5)
        lab("To adopt", (G.V_A[0], 0), (4, -6), "right", G.ADOPT_TXT, 12)
        lab("To reject", (G.V_R[0], 0), (-4, -6), "left", G.REJECT_TXT, 12)
        ax.set_xlim(-.04, 1.9); ax.set_ylim(-.04, H + .08); ax.set_aspect("equal"); ax.set_anchor("W"); ax.axis("off")
        scol = G.UNCERTAIN_TXT if cert < conf else G.DEBATE_TXT if v0 == 0 else G.ADOPT_TXT if v0 == 1 else G.REJECT_TXT
        ax.text(1.1, .76, ttl, ha="left", va="center", fontsize=16, fontweight="bold", color=INK)
        ax.text(1.1, .58, f"certitude {cert*100:.0f} %", ha="left", va="center", fontsize=13, fontweight="bold", color=INK)
        ax.text(1.1, .34, "Incertain\n(< 80 %)" if cert < conf else "verdict affiché\n(≥ 80 %)", ha="left", va="center", fontsize=12,
                fontweight="bold", color=scol, linespacing=1.15)
    ax = fig.add_subplot(gs[1, :])
    n = np.array([15, 40, 100, 400])
    ser = {"A sans": [.191, .121, .079, .040], "A avec": [.067, .039, .023, .011],
           "B sans": [.231, .169, .116, .063], "B avec": [.061, .042, .024, .020]}
    for k, v in ser.items():
        col, mk, ls = (INK, "o", "-") if k.startswith("A") else (MUTED, "s", "--")
        ax.plot(n, v, color=col, marker=mk, ls=ls, lw=3, ms=10, mfc=col if "avec" in k else "white", mew=2.4, zorder=4)
    ax.set_xscale("log"); ax.set_xticks(n); ax.set_xticklabels([str(x) for x in n]); ax.minorticks_off()
    ax.set_ylim(0, .31); ax.set_xlim(11, 520)
    ax.set_yticks([0, .1, .2]); ax.set_yticklabels(["0", "10 %", "20 %"])
    ax.set_xlabel("votes par proposition n", fontsize=14)
    ax.grid(color=GRID, zorder=0)
    ax.set_title("Part des verdicts faux : l'état Incertain la divise par 3 à 5", loc="left", fontsize=15.5, pad=8)
    ax.plot([], [], color=INK, ls="-", lw=3, label="A · camps")
    ax.plot([], [], color=MUTED, ls="--", lw=3, label="B · Leik redressé")
    ax.plot([], [], color=INK, marker="o", ls="", ms=10, mfc="white", mew=2.4, label="sans état Incertain")
    ax.plot([], [], color=INK, marker="o", ls="", ms=10, mfc=INK, mew=2.4, label="avec état Incertain")
    ax.legend(loc="upper right", frameon=False, fontsize=13.5, ncol=2, columnspacing=1.4, handlelength=1.8, bbox_to_anchor=(1.0, 1.02))
    save(fig, "p5_halos_erreur")


# ------------------------------------------------------------------ p6 : auto-configuration
def p6():
    sys.path.insert(0, G.PROTO)
    import autoconfig as AC
    data = json.load(open(os.path.join(G.PROTO, "data.json")))
    sug = AC.suggest(data)
    W = np.array([q["w"] for q in data])
    tau, delta, minN = sug["tau"], sug["delta"], sug["minN"]
    fig = plt.figure(figsize=(17.4, 4.55))
    gs = fig.add_gridspec(1, 4, wspace=.28, left=.045, right=.995, top=.73, bottom=.2)
    rngj = np.random.default_rng(G.SEED + 6)

    def gapfig(ax, vals, cands, lo, hi, best, label, ttl, sub, hotcol=G.DEBATE_FILL):
        ws = [c[1] for c in cands]
        top = max(ws)
        order = sorted(cands, key=lambda c: -c[1])
        for m, w_ in cands:
            hot = w_ >= top - 1e-9
            ax.add_patch(Rectangle((m - w_ / 2, .0), w_, 1, fc=hotcol if hot else "#D9DDE3", ec="white", lw=1.2, alpha=.55 if hot else .8, zorder=1))
        second_left = order[1][0] < order[0][0]
        for rank, (m, w_) in enumerate(order[:2]):
            x_lab = (m + w_ / 2 + .003 if second_left else m - w_ / 2 - .003) if rank == 0 else m
            ha_lab = ("left" if second_left else "right") if rank == 0 else "center"
            ax.text(x_lab, .93, ("1er" if rank == 0 else "2e") + "\n" + f"{w_:.3f}".replace(".", ","),
                    ha=ha_lab, va="top", fontsize=14.5,
                    fontweight="bold" if rank == 0 else "normal", color=INK, zorder=6)
        yj = rngj.uniform(.08, .44, len(vals))
        ax.scatter(vals, yj, s=70, color=INK, zorder=5, lw=0)
        ax.axvline(best, color=INK, lw=3, zorder=7)
        ax.text(best + .004, .5, f"{label} = {best:.2f}".replace(".", ","), fontsize=19, fontweight="bold", va="center", ha="left", zorder=8,
                bbox=dict(fc="white", ec="none", pad=2))
        ax.set_xlim(lo, hi); ax.set_ylim(0, 1)
        ax.set_yticks([])
        for sp in ("left", "right", "top"):
            ax.spines[sp].set_visible(False)
        ax.text(0, 1.2, ttl, transform=ax.transAxes, fontsize=21, fontweight="bold", va="bottom")
        ax.text(0, 1.08, sub, transform=ax.transAxes, fontsize=14, color=MUTED, va="bottom")

    a1 = fig.add_subplot(gs[0, 0])
    gapfig(a1, W[:, 1][(W[:, 1] >= .30) & (W[:, 1] <= .55)], sug["scanTau"], .30, .55, tau, "τ",
           "① Seuil de débat τ", "milieu du plus grand trou entre les points")
    a1.set_xlabel("part de débat w_debate")
    rest = W[W[:, 1] < tau]
    a2 = fig.add_subplot(gs[0, 1])
    ev = np.abs(rest[:, 2] - rest[:, 0])
    gapfig(a2, ev[(ev >= .05) & (ev <= .25)], sug["scanDelta"], .05, .25, delta, "δ",
           "② Bande neutre δ", "même règle, sur |adopt − reject|", hotcol=G.INDIFF)
    a2.set_xlabel("avance |adopt − reject|")
    a3 = fig.add_subplot(gs[0, 2])
    ns = sorted({q["n"] for q in data})
    blur = {n_: [] for n_ in ns}
    for q in data:
        blur[q["n"]].append(2 * float(np.sqrt(max(np.linalg.eigvalsh(np.array(q["cov"]))))))
    xs = np.arange(len(ns))
    for i_, n_ in enumerate(ns):
        a3.scatter(np.full(len(blur[n_]), i_) + rngj.uniform(-.12, .12, len(blur[n_])), blur[n_], s=60, color=INK, alpha=.8, lw=0, zorder=4)
    a3.plot(xs, [np.median(blur[n_]) for n_ in ns], color=G.LEIK_C, lw=3.4, marker="o", ms=9, zorder=5, label="médiane")
    a3.axhline(delta, color=INK, lw=2.2, ls=(0, (5, 3)), zorder=3)
    a3.text(len(ns) - .5, delta + .006, "δ", fontsize=17, fontweight="bold", ha="right", va="bottom")
    i_min = ns.index(minN) if minN in ns else 0
    a3.axvspan(i_min - .5, len(ns) - .5, color=G.GINI_C, alpha=.16, lw=0, zorder=0)
    a3.text(i_min - .4, a3.get_ylim()[1] * .95 if False else .56, f"n ≥ {minN}\naffichées", fontsize=17, fontweight="bold", va="top", ha="left", color="#1F6E7D")
    a3.set_xticks(xs); a3.set_xticklabels([str(n_) for n_ in ns], fontsize=12.5)
    a3.set_xlabel("votes par proposition n")
    a3.set_ylim(0, .6)
    a3.set_yticks([0, .2, .4, .6]); a3.set_yticklabels(["0", "0,2", "0,4", "0,6"])
    a3.grid(axis="y", color=GRID, zorder=0)
    a3.text(0, 1.2, "③ Minimum de votes", transform=a3.transAxes, fontsize=21, fontweight="bold", va="bottom")
    a3.text(0, 1.08, "flou du point ≤ δ à partir de n", transform=a3.transAxes, fontsize=14, color=MUTED, va="bottom")
    a3.set_ylabel("flou (rayon à 95 %)")
    a4 = fig.add_subplot(gs[0, 3])
    taus = []
    for k in range(48):
        d2 = [dict(q, w=q["samples"][k]) for q in data]
        taus.append(AC.suggest(d2)["tau"])
    vals, cnt = np.unique(np.round(taus, 2), return_counts=True)
    a4.bar(vals, cnt, width=.008, color=[G.DEBATE_FILL if abs(v - tau) < 1e-6 else "#9AA0AA" for v in vals], zorder=3)
    a4.set_xlim(.29, .56)
    a4.set_xlabel("τ suggéré")
    a4.set_ylabel("tirages sur 48")
    a4.grid(axis="y", color=GRID, zorder=0)
    a4.text(0, 1.2, "④ Limite : τ est instable", transform=a4.transAxes, fontsize=21, fontweight="bold", va="bottom")
    a4.text(0, 1.08, "chaque point remplacé par un de ses rééchantillons", transform=a4.transAxes, fontsize=14, color=MUTED, va="bottom")
    a4.annotate(f"0,41 : seulement {int(cnt[list(np.round(vals,2)).index(tau)])} cas", (tau, cnt[list(np.round(vals, 2)).index(tau)]),
                xytext=(.43, cnt.max() * .82), fontsize=14.5, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
    for ax in (a1, a2, a3, a4):
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    print("autoconfig", sug["tau"], sug["delta"], sug["minN"], "tau resample range", min(taus), max(taus))
    save(fig, "p6_autoconfig")


FIGS = {"p1": p1, "p2": p2, "p3": p3, "p4": p4, "p5": p5, "p6": p6}
if __name__ == "__main__":
    for k in (sys.argv[1:] or FIGS):
        FIGS[k]()
        print("ok", k)
