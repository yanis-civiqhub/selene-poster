"""§ e–f : régions de décision et auto-configuration (autoconfig.py relancé sur data.json, stabilité,
unités, variantes). Lecture seule de triangle-interactions/. Graine 20261203.
Figures : fig6_regions_decision, fig7_autoconfig."""
import sys
sys.dont_write_bytecode = True
import os
import json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import geom as G

sys.path.insert(0, G.PROTO)
import autoconfig as AC  # noqa: E402  (fonctions pures ; son __main__ n'est pas exécuté)

rng = np.random.default_rng(G.SEED + 3)


def hdr(s):
    print("\n" + "=" * 100 + "\n" + s + "\n" + "=" * 100)


TAU, DELTA = 0.40, 0.15
hdr("V3.1  Aires des régions de décision (mesure uniforme sur le triangle)")
for tau, delta in ((0.40, 0.15), (0.41, 0.17), (0.45, 0.15)):
    u = rng.dirichlet(np.ones(3), 1_000_000)     # uniforme sur le triangle
    c = np.bincount(G.classify_code(u, tau, delta), minlength=4) / len(u)
    print(f"tau={tau}, delta={delta} : MC debate {c[0]:.4f} adopt {c[1]:.4f} reject {c[2]:.4f} indiff {c[3]:.4f} | "
          f"théorie debate (1-tau)^2 = {(1-tau)**2:.4f}, indiff 2·delta·tau = {2*delta*tau:.4f} (si delta <= 1-tau)")
print("Lecture sous A : debate <=> 2·min(f,g) >= tau <=> camp minoritaire >= tau/2 ; indifferent => neutres > 1 - tau - delta")
P = rng.dirichlet(np.ones(5), 300_000)
WA = G.A_w(P); g, n, f = G.camps(P)
ind = G.classify_code(WA, TAU, DELTA) == 3
print(f"vérif. A : min(neutres) parmi les « indifferent » = {n[ind].min():.4f} (borne 1 - tau - delta = {1-TAU-DELTA:.2f}) ; "
      f"debate <=> min(f,g) >= tau/2 : {np.all((G.classify_code(WA,TAU,DELTA)==0) == (np.minimum(f,g) >= TAU/2))}")

hdr("V3.2  autoconfig.suggest relancé sur data.json (variante B, poids redressés précalculés)")
data = json.load(open(os.path.join(G.PROTO, "data.json")))
auto = json.load(open(os.path.join(G.PROTO, "auto.json")))
s = AC.suggest(data)
print({k: v for k, v in s.items() if not k.startswith("scan")})
same = all(s[k] == auto[k] for k in ("tau", "delta", "conf", "minN", "counts", "meanCert", "blurByN"))
print(f"identique à auto.json (tau, delta, conf, minN, counts, meanCert, blurByN) : {same}")
gaps = sorted(s["scanTau"], key=lambda c: -c[1])
print(f"trous candidats pour tau (milieu, largeur), triés : {gaps[:4]}")
gd = sorted(s["scanDelta"], key=lambda c: -c[1])
print(f"trous candidats pour delta : {gd}")
print(f"marge entre 1er et 2e trou pour tau : {gaps[0][1] - gaps[1][1]:.3f} (milieux {gaps[0][0]} et {gaps[1][0]})")

hdr("V3.3  Stabilité de la suggestion : (a) chaque point remplacé par un de ses 48 rééchantillons ; (b) retrait d'une proposition")
res = []
for k in range(48):
    d2 = [dict(p, w=p["samples"][k]) for p in data]
    r = AC.suggest(d2)
    res.append((r["tau"], r["delta"], r["minN"]))
res = np.array(res)
for j, nm in enumerate(("tau", "delta", "minN")):
    vals, cnt = np.unique(res[:, j], return_counts=True)
    print(f"(a) {nm:5s} : " + ", ".join(f"{v:g}×{c}" for v, c in zip(vals, cnt)))
loo = []
for i in range(len(data)):
    r = AC.suggest(data[:i] + data[i + 1:])
    loo.append((r["tau"], r["delta"], r["minN"]))
loo = np.array(loo)
for j, nm in enumerate(("tau", "delta", "minN")):
    vals, cnt = np.unique(loo[:, j], return_counts=True)
    print(f"(b) {nm:5s} : " + ", ".join(f"{v:g}×{c}" for v, c in zip(vals, cnt)))

hdr("V3.4  Le « flou » : unités et couverture réelle")
blur = np.array([2 * np.sqrt(max(np.linalg.eigvalsh(np.array(p["cov"])))) for p in data])
S = np.array([p["samples"] for p in data])            # (30, 48, 3)
Xs = G.xy(S)
rad95 = np.array([np.quantile(np.linalg.norm(x - x.mean(0), axis=1), .95) for x in Xs])
e = S[..., 2] - S[..., 0]
e_half95 = np.array([np.quantile(np.abs(v - v.mean()), .95) for v in e])
print(f"flou = 2·sqrt(lambda_max) (écran) : médiane {np.median(blur):.3f} ; rayon empirique à 95 % des 48 échantillons : médiane {np.median(rad95):.3f}")
print(f"rapport rayon95 / flou : médiane {np.median(rad95/blur):.2f} (couverture d'un disque de rayon 2·sigma_max : entre 86,5 % (isotrope) et 95,4 % (dégénéré))")
print(f"unités : un écart delta sur e = w_adopt - w_reject déplace le point de delta/2 à l'écran (côté 1) ; "
      f"demi-largeur 95 % de e : médiane {np.median(e_half95):.3f} vs flou {np.median(blur):.3f}")
ns = np.array([p["n"] for p in data])
for nn in sorted(set(ns)):
    sel = ns == nn
    print(f"  n={nn:3d} ({sel.sum()} prop.) : flou médian {np.median(blur[sel]):.3f} ; demi-largeur95(e) médiane {np.median(e_half95[sel]):.3f}")

hdr("V3.5  Variantes de réglage (proposées) sur le même jeu")
W = np.array([p["w"] for p in data])
wd = np.sort(W[:, 1])
# Fisher–Jenks à 2 classes (= Otsu 1D) : coupure minimisant la variance intra-classes, restreinte à [0.30, 0.55]
best = None
for i in range(1, len(wd)):
    cut = (wd[i - 1] + wd[i]) / 2
    if not (0.30 <= cut <= 0.55):
        continue
    ss = ((wd[:i] - wd[:i].mean()) ** 2).sum() + ((wd[i:] - wd[i:].mean()) ** 2).sum()
    if best is None or ss < best[0]:
        best = (ss, cut)
print(f"Fisher–Jenks 2 classes sur w_debate (coupure dans [0,30 ; 0,55]) : tau = {best[1]:.3f}")
grid_t = np.round(np.arange(0.30, 0.551, 0.01), 2)
grid_d = np.round(np.arange(0.05, 0.251, 0.01), 2)
mc = np.zeros((len(grid_t), len(grid_d)))
for a, tau in enumerate(grid_t):
    for b, de in enumerate(grid_d):
        base = G.classify_code(W, tau, de)
        cs = G.classify_code(S, tau, de)
        mc[a, b] = (cs == base[:, None]).mean()
a, b = np.unravel_index(np.argmax(mc), mc.shape)
print(f"certitude moyenne max sur la grille : tau = {grid_t[a]}, delta = {grid_d[b]} (certitude moyenne {mc[a,b]:.3f}) ; "
      f"aux défauts (0,40 ; 0,15) : {mc[list(grid_t).index(0.40), list(grid_d).index(0.15)]:.3f} ; "
      f"à la suggestion (0,41 ; 0,17) : {mc[list(grid_t).index(0.41), list(grid_d).index(0.17)]:.3f}")
print("attention : la certitude moyenne croît mécaniquement quand une région absorbe tout (tau -> 1) ; ce critère n'a de sens que borné (ici [0,30 ; 0,55]).")

hdr("V3.6  Dépendance à la transformation : même algorithme sur les mêmes comptes, transformation A")
rngA = np.random.default_rng(20261202)
dataA = []
for p in data:
    c = np.array(p["counts"], float)
    post = rngA.dirichlet(c + 0.5, size=400)
    Wp = G.A_w(post)
    dataA.append(dict(n=p["n"], w=G.A_w(c).round(4).tolist(), samples=Wp[:48].round(3).tolist(),
                      cov=np.round(np.cov(G.xy(Wp).T), 6).tolist()))
sA = AC.suggest(dataA)
print("A :", {k: v for k, v in sA.items() if not k.startswith("scan")})
print("B :", {k: v for k, v in s.items() if not k.startswith("scan")})
vB = [AC.judge(p, s["tau"], s["delta"])[2] for p in data]
vA = [AC.judge(p, sA["tau"], sA["delta"])[2] for p in dataA]
agree = np.mean([x == y for x, y in zip(vA, vB)])
print(f"accord des verdicts A vs B (chacun à sa suggestion, sans minN) : {agree:.2f} ; désaccords :")
for p, x, y in zip(data, vA, vB):
    if x != y:
        print(f"   {p['counts']} n={p['n']} : A {x} / B {y}")

# ------------------------------------------------------------------ figures
plt = G.style()
from matplotlib.patches import Polygon  # noqa: E402


fig, ax = plt.subplots(figsize=(9, 8.6))
res_ = 600
gx = np.linspace(-.02, 1.02, res_); gy = np.linspace(-.02, G.H + .02, res_)
X, Y = np.meshgrid(gx, gy)
# barycentriques à partir de l'écran
Mx = np.array([[G.V_R[0], G.V_D[0], G.V_A[0]], [G.V_R[1], G.V_D[1], G.V_A[1]], [1, 1, 1]])
inv = np.linalg.inv(Mx)
Wg = np.einsum("ij,jkl->ikl", inv, np.stack([X, Y, np.ones_like(X)]))
Wg = np.moveaxis(Wg, 0, -1)
inside = (Wg >= -1e-9).all(-1)
code = G.classify_code(Wg, TAU, DELTA).astype(float)
code[~inside] = np.nan
from matplotlib.colors import ListedColormap  # noqa: E402
cmap = ListedColormap([G.DEBATE_FILL, G.ADOPT, G.REJECT, G.INDIFF])
ax.imshow(code, origin="lower", extent=(gx[0], gx[-1], gy[0], gy[-1]), cmap=cmap, vmin=-.5, vmax=3.5, alpha=.28,
          interpolation="nearest")
G.draw_frame(ax)
a, b = G.xy(np.array([1 - TAU, TAU, 0])), G.xy(np.array([0, TAU, 1 - TAU]))
ax.plot([a[0], b[0]], [a[1], b[1]], color=G.DEBATE, lw=3)
for sgn in (-1, 1):
    e_ = sgn * DELTA
    p0 = G.xy(G.w_of_td((1 + e_) / 2, 0)); p1 = G.xy(G.w_of_td((1 + e_) / 2, TAU))
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=G.INK, lw=2, ls=(0, (5, 3)))
ax.annotate("w_debate = τ", G.xy(np.array([0, TAU, 1 - TAU])), xytext=(12, 0), textcoords="offset points",
            color=G.DEBATE_TXT, fontsize=16, fontweight="semibold", ha="left", va="center")
ax.annotate("|w_adopt − w_reject| < δ", G.xy(G.w_of_td(0.5 + DELTA / 2, TAU * .55)), xytext=(240, 40),
            textcoords="offset points", fontsize=15, color=G.INK, arrowprops=dict(arrowstyle="-", color=G.MUTED))
txt = {"To debate": (G.xy(np.array([.24, .52, .24])), G.DEBATE_TXT, f"{(1-TAU)**2:.0%} de l'aire"),
       "To adopt": (G.xy(np.array([.1, .12, .78])), G.ADOPT_TXT, f"{(1-(1-TAU)**2-2*DELTA*TAU)/2:.0%}"),
       "To reject": (G.xy(np.array([.72, .2, .08])), G.REJECT_TXT, f"{(1-(1-TAU)**2-2*DELTA*TAU)/2:.0%}"),
       "Indifferent": (G.xy(G.w_of_td(.5, TAU * .35)), "#5E5858", f"{2*DELTA*TAU:.0%}")}
for k, (pt, col, sub) in txt.items():
    if k != "Indifferent":
        ax.text(pt[0], pt[1], f"{sub}", ha="center", va="center", fontsize=15, color=col, fontweight="semibold")
ax.text(*G.xy(G.w_of_td(.5, TAU * .28)), f"Indiff.\n{2*DELTA*TAU:.0%}", ha="center", va="center", fontsize=13, color="#4A4545")
ax.set_title(f"Régions de décision · τ = {TAU}, δ = {DELTA}", loc="left")
ax.text(-.1, -.3, "Sous A : débat ⇔ camp minoritaire ≥ τ/2 = 20 % ;\nindifférent ⇒ neutres > 1 − τ − δ = 45 %.",
        fontsize=14, color=G.MUTED, va="top")
ax.set_ylim(-.46, G.H + .17)
G.save(fig, "fig6_regions_decision")

fig, axes = plt.subplots(1, 3, figsize=(21, 6.4), gridspec_kw=dict(width_ratios=[1.25, 1, 1.1]))
ax = axes[0]
wdv = W[:, 1]
mxw = max(w for _, w in s["scanTau"])
for mid_, wid in s["scanTau"]:
    ax.add_patch(plt.Rectangle((mid_ - wid / 2, 0), wid, 1, color=G.DEBATE_FILL, alpha=.35 * wid / mxw, lw=0))
ax.add_patch(plt.Rectangle((gaps[1][0] - gaps[1][1] / 2, 0), gaps[1][1], 1, fill=False, ec=G.MUTED, lw=1.5, ls="--"))
ax.vlines(wdv, 0, 1, color=G.DEBATE, lw=2.2, alpha=.9)
ax.axvspan(0, .30, ymax=1 / 1.25, color=G.GRID, alpha=.7, lw=0); ax.axvspan(.55, 1, ymax=1 / 1.25, color=G.GRID, alpha=.7, lw=0)
ax.axvline(s["tau"], ymax=1.05 / 1.25, color=G.INK, lw=3)
ax.text(s["tau"], 1.08, f"τ = {s['tau']}", ha="right", fontsize=16, fontweight="semibold")
ax.text(gaps[1][0], 1.08, f"2e trou ({gaps[1][1]:.3f}\ncontre {gaps[0][1]:.3f})", ha="center", fontsize=12, color=G.MUTED)
ax.set_xlim(0, 1); ax.set_ylim(0, 1.25); ax.set_yticks([])
ax.set_xlabel("w_debate des 30 propositions (zone grise : hors recherche)"); ax.set_title("1 · seuil de débat : plus grand trou", loc="left")
ax.spines["left"].set_visible(False)
ax = axes[1]
rest = W[W[:, 1] < s["tau"]]
ev = np.abs(rest[:, 2] - rest[:, 0])
ax.vlines(ev, 0, 1, color=G.INK, lw=2.2, alpha=.8)
mxd = max(w for _, w in s["scanDelta"])
for mid_, wid in s["scanDelta"]:
    ax.add_patch(plt.Rectangle((mid_ - wid / 2, 0), wid, 1, color=G.INDIFF, alpha=.4 * wid / mxd, lw=0))
ax.axvspan(0, .05, ymax=1 / 1.25, color=G.GRID, alpha=.7, lw=0); ax.axvspan(.25, 1, ymax=1 / 1.25, color=G.GRID, alpha=.7, lw=0)
ax.axvline(s["delta"], ymax=1.05 / 1.25, color=G.INK, lw=3)
ax.text(s["delta"], 1.08, f"δ = {s['delta']}", ha="left", fontsize=16, fontweight="semibold")
ax.set_xlim(0, 1); ax.set_ylim(0, 1.25); ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.set_xlabel("|w_adopt − w_reject| sous τ"); ax.set_title("2 · bande neutre", loc="left")
ax = axes[2]
bb = np.array(s["blurByN"])
ax.scatter(ns, blur, s=50, color=G.MUTED, alpha=.6, label="flou de chaque proposition")
ax.plot(bb[:, 0], bb[:, 1], "-o", color=G.INK, ms=9, label="médiane par palier n")
ax.axhline(s["delta"], color=G.INDIFF, lw=2.5, ls="--"); ax.text(420, s["delta"] + .006, "δ", fontsize=16)
ax.axvline(s["minN"], color=G.GINI_C, lw=2.5); ax.text(s["minN"] * 1.06, .035, f"minimum = {s['minN']} votes", color="#1F6E7D", fontsize=14)
ax.set_xscale("log"); ax.set_xticks([15, 40, 100, 400]); ax.set_xticklabels(["15", "40", "100", "400"]); ax.minorticks_off()
ax.set_xlabel("votes par proposition"); ax.set_ylabel("flou = 2·√λmax (écran)")
ax.set_title("3 · minimum de votes", loc="left"); ax.legend(frameon=False, fontsize=13, loc="upper right")
G.save(fig, "fig7_autoconfig")
print("\nfigures : fig6_regions_decision, fig7_autoconfig")
