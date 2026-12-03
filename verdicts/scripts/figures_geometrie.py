"""Figures géométriques : fig1 (Leik et encoches), fig2 (images Leik / A / B et points remarquables),
fig3 (déformation de B), fig4 (densités induites par Dirichlet(1)), fig8 (halos à n = 40). Graine 20261203."""
import sys
sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import geom as G

rng = np.random.default_rng(G.SEED + 8)
plt = G.style()
from matplotlib.patches import Polygon  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402


def sxy(t, d):
    return G.xy(G.w_of_td(np.asarray(t, float), np.asarray(d, float)))


POLY_TD = np.vstack([G.DPT, G.S])                      # polygone atteignable de Leik (hors moustaches)

# ------------------------------------------------------------------ fig1
fig, ax = plt.subplots(figsize=(9.5, 9))
tri = np.array([G.V_D, G.V_A, G.V_R])
ax.add_patch(Polygon(tri, closed=True, facecolor="#F1EFEF", edgecolor="none", zorder=0))
ax.add_patch(Polygon(sxy(POLY_TD[:, 0], POLY_TD[:, 1]), closed=True, facecolor="#DCE3EE", edgecolor="none", zorder=1))
for i in range(4):                                     # encoches
    a, b, c = sxy([i / 4, (2 * i + 1) / 8, (i + 1) / 4], [0, 1 / 4, 0])
    ax.add_patch(Polygon([a, b, c], closed=True, facecolor="white", edgecolor=G.MUTED, hatch="///", lw=1.2, zorder=2))
P = rng.dirichlet(np.ones(5), 2500)
X = G.xy(G.leik_w(P))
ax.scatter(X[:, 0], X[:, 1], s=5, color=G.INK, alpha=.35, lw=0, zorder=3)
for a_, b_ in (([0, 1 / 8], [0, 1 / 4]), ([7 / 8, 1], [1 / 4, 0])):
    q = sxy(a_, b_)
    ax.plot(q[:, 0], q[:, 1], color=G.INK, lw=4, zorder=4, solid_capstyle="round")
G.draw_frame(ax)
for k in range(5):
    p = sxy(k / 4, 0)
    ax.scatter(*p, s=170, color=G.LIKERT[k], edgecolor=G.INK, lw=1.5, zorder=7)
    ax.annotate(f"{k+1}", p, xytext=(16, -10), textcoords="offset points", fontsize=16, fontweight="semibold")
pk = sxy(3 / 8, 1 / 4)
ax.annotate("moitié 2 / moitié 3\n(sommet d'encoche)", pk, xytext=(150, -150), textcoords="offset points", fontsize=14,
            arrowprops=dict(arrowstyle="-", color=G.MUTED))
wk = sxy(1 / 16, 1 / 8)
ax.annotate("moustache : médiane 1, t ≤ 1/8\n(ex. 87,5 % « 1 » + 12,5 % « 5 »)", wk, xytext=(-150, -40), textcoords="offset points",
            fontsize=13, ha="center", arrowprops=dict(arrowstyle="-", color=G.MUTED))
ax.text(0.86, 0.30, "4 encoches\n= 1/(K−1) = 25 %\nde l'aire", fontsize=16, color=G.INK, ha="left")
ax.set_title("Image de Δ⁴ par Leik (K = 5)", loc="left")
G.save(fig, "fig1_leik_encoches")

# ------------------------------------------------------------------ fig2
PTS = [("1", [1, 0, 0, 0, 0]), ("2", [0, 1, 0, 0, 0]), ("3", [0, 0, 1, 0, 0]), ("4", [0, 0, 0, 1, 0]), ("5", [0, 0, 0, 0, 1]),
       ("½1·2", [.5, .5, 0, 0, 0]), ("½2·3", [0, .5, .5, 0, 0]), ("½3·4", [0, 0, .5, .5, 0]), ("½4·5", [0, 0, 0, .5, .5]),
       ("1|5", [.5, 0, 0, 0, .5]), ("2|4", [0, .5, 0, .5, 0]), ("unif.", [.2] * 5)]
fig, axes = plt.subplots(1, 3, figsize=(24, 8.6))
for ax, (nm, fn) in zip(axes, (("Leik brut", G.leik_w), ("A · camps", G.A_w), ("B · Leik redressé", G.B_w))):
    if nm == "Leik brut":
        ax.add_patch(Polygon(sxy(POLY_TD[:, 0], POLY_TD[:, 1]), closed=True, facecolor="#DCE3EE", edgecolor="none"))
        for i in range(4):
            a, b, c = sxy([i / 4, (2 * i + 1) / 8, (i + 1) / 4], [0, 1 / 4, 0])
            ax.add_patch(Polygon([a, b, c], closed=True, facecolor="white", edgecolor=G.MUTED, hatch="///", lw=1))
    else:
        ax.add_patch(Polygon(np.array([G.V_D, G.V_A, G.V_R]), closed=True, facecolor="#DCE3EE", edgecolor="none"))
    G.draw_frame(ax)
    groups = {}
    for lab, p in PTS:
        q = G.xy(fn(np.array(p, float)))
        key = tuple(np.round(q, 4))
        groups.setdefault(key, []).append(lab)
    for key, labs in groups.items():
        q = np.array(key)
        col = G.LIKERT[int(labs[0]) - 1] if labs[0].isdigit() else ("white")
        ax.scatter(*q, s=190, color=col, edgecolor=G.INK, lw=1.8, zorder=8)
        nrm = np.array([G.H, -0.5])                       # normale sortante du rail
        if np.linalg.norm(q - G.V_D) < 1e-3 or labs == ["unif."]:
            off, ha = (-14, 0), "right"
        elif np.linalg.norm(q - G.V_A) < 1e-3:
            off, ha = (12, -22), "left"
        elif abs(G.w_of_td(0, 0)[1]) < 9 and np.isclose((q - G.V_R) @ nrm, 0, atol=1e-6):
            off, ha = tuple(nrm * 22), "left"
        else:
            off, ha = (14, 0), "left"
        ax.annotate(" = ".join(labs), q, xytext=off, textcoords="offset points", fontsize=15, ha=ha, va="center",
                    fontweight="semibold", zorder=9, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=.85))
    ax.set_title(nm, loc="left")
fig.text(0.01, 0.10, "1…5 = unanimités · ½a·b = moitié / moitié sur deux niveaux voisins · 1|5, 2|4 = bipolaires 50/50 · "
         "3 = tout neutre · unif. = uniforme", fontsize=15, color=G.MUTED)
G.save(fig, "fig2_points_remarquables_A_B")

# ------------------------------------------------------------------ fig3
fig, axes = plt.subplots(1, 2, figsize=(19, 8.8))
cols = ["#EEF1F6", "#DCE3EE"]
lines_t = np.linspace(0.05, 0.95, 19)
lines_d = np.linspace(0.05, 0.95, 19)
for ax, mode in zip(axes, ("src", "dst")):
    for i in range(G.NPIECE):
        trg = np.array([G.DPT, G.S[i], G.S[i + 1]]) if mode == "src" else np.array([G.DPT, G.T[i], G.T[i + 1]])
        ax.add_patch(Polygon(sxy(trg[:, 0], trg[:, 1]), closed=True, facecolor=cols[i % 2], edgecolor="white", lw=2))
        c = trg.mean(0)
        ax.text(*sxy(c[0], c[1] * (0.9 if mode == "src" else 1)), f"{i}", fontsize=14, color=G.MUTED, ha="center", va="center")
    for tv in lines_t:                                   # iso-t (verticales dans (t, d))
        dd = np.linspace(0, 2 * min(tv, 1 - tv), 300)
        ok = dd >= G.leik_lower(np.full_like(dd, tv)) - 1e-12
        tt, d2 = np.full(ok.sum(), tv), dd[ok]
        if mode == "dst":
            tt, d2 = G.straighten_td(tt, d2)
        q = sxy(tt, d2)
        ax.plot(q[:, 0], q[:, 1], color=G.ADOPT, lw=1.3, alpha=.9)
    for dv in lines_d:                                   # iso-d
        tt = np.linspace(dv / 2, 1 - dv / 2, 600)
        ok = dv >= G.leik_lower(tt) - 1e-12
        segs = np.split(np.arange(len(tt))[ok], np.where(np.diff(np.arange(len(tt))[ok]) > 1)[0] + 1)
        for sg in segs:
            if len(sg) < 2:
                continue
            t2, d2 = tt[sg], np.full(len(sg), dv)
            if mode == "dst":
                t2, d2 = G.straighten_td(t2, d2)
            q = sxy(t2, d2)
            ax.plot(q[:, 0], q[:, 1], color=G.DEBATE, lw=1.3, alpha=.9)
    G.draw_frame(ax)
    if mode == "src":
        for i in range(7):
            a, b = sxy(*G.S[i]), sxy(*G.T[i])
            if np.linalg.norm(a - b) > 1e-6:
                ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=G.INK, lw=2, mutation_scale=18), zorder=9)
            ax.scatter(*a, s=60, color=G.INK, zorder=10)
        for a_, b_ in (([0, 1 / 8], [0, 1 / 4]), ([7 / 8, 1], [1 / 4, 0])):
            q = sxy(a_, b_)
            ax.plot(q[:, 0], q[:, 1], color=G.INK, lw=4, solid_capstyle="round")
        ax.set_title("Leik : éventail de 6 triangles depuis Debate", loc="left")
    else:
        for i in range(7):
            ax.scatter(*sxy(*G.T[i]), s=60, color=G.INK, zorder=10)
        ax.set_title("B : chaque triangle envoyé par une application affine", loc="left")
fig.text(0.01, 0.06, "vert : iso-moyenne t · framboise : iso-dispersion d · flèches : S_i → T_i (sommets d'encoche ramenés sur le rail) · "
         "traits épais : moustaches écrasées sur leur sommet · pièces 1–4 : t inchangé ; déterminants 4/3, 2, 1, 1, 2, 4/3",
         fontsize=14, color=G.MUTED)
G.save(fig, "fig3_deformation_B")

# ------------------------------------------------------------------ fig4
P = rng.dirichlet(np.ones(5), 3_000_000)
cmap = LinearSegmentedColormap.from_list("seq", ["#FFFFFF", "#C9D3E6", "#6F86B8", "#2C448B", "#14204A"])
fig, axes = plt.subplots(1, 3, figsize=(24, 9.4))
nx, ny = 90, 78
xe = np.linspace(0, 1, nx + 1); ye = np.linspace(0, G.H, ny + 1)
cell = (xe[1] - xe[0]) * (ye[1] - ye[0]); tri_area = np.sqrt(3) / 4
Xc, Yc = np.meshgrid((xe[:-1] + xe[1:]) / 2, (ye[:-1] + ye[1:]) / 2, indexing="ij")
Mx = np.array([[G.V_R[0], G.V_D[0], G.V_A[0]], [G.V_R[1], G.V_D[1], G.V_A[1]], [1, 1, 1]])
Wc = np.moveaxis(np.einsum("ij,jkl->ikl", np.linalg.inv(Mx), np.stack([Xc, Yc, np.ones_like(Xc)])), 0, -1)
inside = (Wc >= -0.004).all(-1)
info = {}
for ax, (nm, fn) in zip(axes, (("Leik brut", G.leik_w), ("A · camps", G.A_w), ("B · Leik redressé", G.B_w))):
    W = fn(P)
    X = G.xy(W)
    Hh, _, _ = np.histogram2d(X[:, 0], X[:, 1], bins=[xe, ye])
    dens = Hh / len(P) / (cell / tri_area)
    dens[~inside] = np.nan
    im = ax.imshow(dens.T, origin="lower", extent=(0, 1, 0, G.H), cmap=cmap, vmin=0, vmax=4, interpolation="nearest")
    G.draw_frame(ax, rail=False)
    edge = ((W.min(1) < 1e-12)).mean()
    vert = (W.max(1) > 1 - 1e-12).mean()
    ax.set_title(nm, loc="left")
    ax.text(0.5, -0.20, f"P(w_debate ≥ 0,40) = {(W[:, 1] >= .4).mean():.2f}\nmasse sur un côté {edge:.1%} · sur un sommet {vert:.2%}",
            ha="center", fontsize=15, color=G.INK, va="top")
    info[nm] = (edge, vert)
cb = fig.colorbar(im, ax=axes, fraction=0.015, pad=0.01)
cb.set_label("densité / densité uniforme")
fig.suptitle("Densité induite par la loi uniforme sur Δ⁴ (Dirichlet(1), 3 millions de tirages)", x=0.01, ha="left", fontsize=19)
G.save(fig, "fig4_densites_induites")
print("fig4 : part sur un côté / sur un sommet :", {k: (round(a, 4), round(b, 5)) for k, (a, b) in info.items()})

# ------------------------------------------------------------------ fig8
EX = [("adoption nette", [0, .1, .15, .35, .4]), ("rejet doux", [.1, .5, .3, .1, 0]), ("clivage", [.4, .05, .1, .05, .4]),
      ("neutres majoritaires", [.05, .15, .6, .15, .05]), ("uniforme", [.2] * 5), ("pour, intensité partagée", [0, 0, .1, .45, .45])]
n = 40
fig, axes = plt.subplots(1, 3, figsize=(24, 8.6))
for ax, (nm, fn) in zip(axes, (("Leik brut", G.leik_w), ("A · camps", G.A_w), ("B · Leik redressé", G.B_w))):
    G.draw_frame(ax)
    sd = []
    for lab, p in EX:
        c = np.round(np.array(p) * n)
        c[np.argmax(c)] += n - c.sum()
        draws = rng.dirichlet(c + 0.5, 300)
        X = G.xy(fn(draws))
        w0 = fn(c / n)
        v = G.VERDICTS[int(G.classify_code(w0, .40, .15))]
        col = G.VCOL[v] if v != "indifferent" else "#7A7373"
        ax.scatter(X[:, 0], X[:, 1], s=7, color=col, alpha=.35, lw=0)
        q = G.xy(w0)
        ax.scatter(*q, s=120, color=col, edgecolor=G.INK, lw=1.5, zorder=8)
        sd.append(np.sqrt(np.trace(np.cov(X.T))))
    ax.set_title(f"{nm} · halo médian {np.median(sd):.3f}", loc="left")
fig.text(0.01, 0.10, "6 profils (adoption nette, rejet doux, clivage 1|5, neutres majoritaires, uniforme, pour à intensité partagée) · "
         "n = 40 · 300 tirages Dirichlet(comptes + ½) · couleur = verdict à τ = 0,40, δ = 0,15", fontsize=14, color=G.MUTED)
G.save(fig, "fig8_halos_n40")
print("figures : fig1_leik_encoches, fig2_points_remarquables_A_B, fig3_deformation_B, fig4_densites_induites, fig8_halos_n40")
