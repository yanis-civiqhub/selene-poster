"""§ a–b : mesures, théorème d'image, et propriétés des transformations A (camps) et B (Leik redressé).
Toutes les sorties sont imprimées (recopiées dans resultats.txt par run_all.py). Graine 20261203."""
import sys
sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import geom as G

rng = np.random.default_rng(G.SEED)
np.set_printoptions(precision=4, suppress=True)
TAU, DELTA = 0.40, 0.15


def hdr(s):
    print("\n" + "=" * 100 + "\n" + s + "\n" + "=" * 100)


# ---------------------------------------------------------------------------------------------- 0
hdr("V1.0  B vectorisé == straighten.py (original du prototype)")
sys.path.insert(0, G.PROTO)
from straighten import straighten  # noqa: E402
P = rng.dirichlet(np.ones(5) * .6, 5000)
err = np.abs(G.B_w(P) - np.array([straighten(w) for w in G.leik_w(P)])).max()
print(f"écart max |B_vectorisé - straighten.py| sur 5 000 lois Dirichlet(0.6) : {err:.2e}")

# ---------------------------------------------------------------------------------------------- 1
hdr("V1.1  Mesures de dispersion aux points remarquables (K = 5)")
PTS = {
    "U1 (1,0,0,0,0)": [1, 0, 0, 0, 0], "U2": [0, 1, 0, 0, 0], "U3 tout neutre": [0, 0, 1, 0, 0],
    "U4": [0, 0, 0, 1, 0], "U5": [0, 0, 0, 0, 1],
    "1/2 niveaux 1-2": [.5, .5, 0, 0, 0], "1/2 niveaux 2-3": [0, .5, .5, 0, 0],
    "1/2 niveaux 3-4": [0, 0, .5, .5, 0], "1/2 niveaux 4-5": [0, 0, 0, .5, .5],
    "bipolaire 1/5": [.5, 0, 0, 0, .5], "bipolaire 2/4": [0, .5, 0, .5, 0],
    "uniforme": [.2] * 5, "87,5/12,5 aux pôles": [.875, 0, 0, 0, .125],
}
print(f"{'loi':24s} {'t':>6s} {'Leik':>6s} {'Gini':>6s} {'IQV':>6s} {'Var':>6s} {'TW':>6s} {'1-A /2':>7s} {'ER1.6':>6s}")
for k, p in PTS.items():
    p = np.array(p, float)
    print(f"{k:24s} {G.tmean(p):6.3f} {G.leik_d(p):6.3f} {G.gini_d(p):6.3f} {G.iqv(p):6.3f} {G.var_norm(p):6.3f} "
          f"{G.tastle_wierman_dissent(p):6.3f} {(1 - G.vde_agreement(p)) / 2:7.3f} {G.esteban_ray(p):6.3f}")
q = np.array([0, .5, 0, .5, 0.]); r = np.array([.25, 0, .5, 0, .25])
h45 = np.array([0, 0, 0, .5, .5])
print(f"IQV nominal : IQV(bipolaire 2/4) = {G.iqv(q):.3f} = IQV(1/2 niveaux 4-5) = {G.iqv(h45):.3f} "
      f"(insensible à l'ordre ; Gini ordinal : {G.gini_d(q):.3f} vs {G.gini_d(h45):.3f})")

# ---------------------------------------------------------------------------------------------- 2
hdr("V1.2  Théorème d'image (Leik) : bornes, aire des encoches, masse sur le bord haut, biais Gini")
P = rng.dirichlet(np.ones(5), 400_000)
t, d = G.tmean(P), G.leik_d(P)
print(f"min (d - borne basse) = {np.min(d - G.leik_lower(t)):.2e} ; min (2min(t,1-t) - d) = {np.min(2*np.minimum(t,1-t) - d):.2e}")
u = rng.random((2_000_000, 2)); tt = u[:, 0]; dd = u[:, 1] * 1.0
inside = dd <= 2 * np.minimum(tt, 1 - tt)
reach = inside & (dd >= G.leik_lower(tt))
print(f"part du triangle atteignable (MC uniforme, 2e6 pts) = {reach.sum()/inside.sum():.4f}  (théorie 3/4) ; encoches = {1-reach.sum()/inside.sum():.4f}")
top = np.abs(d - 2 * np.minimum(t, 1 - t)) < 1e-12
print(f"Dirichlet(1) : part exactement sur le bord haut (médiane extrême) = {top.mean():.4f}  (rapport : 0,126)")
for nm, f in [("Gini", G.gini_d), ("Leik", G.leik_d), ("Variance", G.var_norm), ("IQV (nominal)", G.iqv)]:
    print(f"P(dispersion > 1/2 | Dirichlet(1)) {nm:14s} = {(f(P) > .5).mean():.3f}")
WA, WB = G.A_w(P), G.B_w(P)
print(f"P(w_debate > 1/2 | Dirichlet(1)) A (2·min(f,g)) = {(WA[:,1] > .5).mean():.3f}  (théorie Beta(2,2) : 0,500)")
print(f"P(w_debate > 1/2 | Dirichlet(1)) B (Leik redressé) = {(WB[:,1] > .5).mean():.3f}")

# ---------------------------------------------------------------------------------------------- 3
hdr("V1.3  Transformation B : pièces affines exactes (t', d') = M_i (t, d) + c_i, déterminants, monotonie")
pieces = G.B_affine_pieces()
for i, (ct, cd) in enumerate(pieces):
    det = ct[0] * cd[1] - ct[1] * cd[0]
    print(f"pièce {i} : triangle (D, S{i}, S{i+1}) -> (D, T{i}, T{i+1}) ; t' = {ct[0]}·t + {ct[1]}·d + {ct[2]} ; "
          f"d' = {cd[0]}·t + {cd[1]}·d + {cd[2]} ; det = {det} ; dt'/dt le long de (1,±2) = {ct[0]+2*ct[1]}, {ct[0]-2*ct[1]}")
# continuité : les deux pièces voisines donnent la même image sur le rayon partagé D-S_i
mx = 0.0
for i in range(1, G.NPIECE):
    for s in np.linspace(0, 1, 101):
        x = (1 - s) * G.DPT + s * G.S[i]
        a = pieces[i - 1]; b = pieces[i]
        va = [float(a[k][0]) * x[0] + float(a[k][1]) * x[1] + float(a[k][2]) for k in range(2)]
        vb = [float(b[k][0]) * x[0] + float(b[k][1]) * x[1] + float(b[k][2]) for k in range(2)]
        mx = max(mx, abs(va[0] - vb[0]), abs(va[1] - vb[1]))
print(f"continuité : écart max entre pièces voisines sur les rayons partagés D-S_i = {mx:.1e}")

hdr("V1.4  Bijectivité / couverture (inverse explicite sur une grille du triangle)")
g = np.linspace(0, 1, 401)
TT, DD = np.meshgrid(g, g)
msk = DD <= 2 * np.minimum(TT, 1 - TT) + 1e-15
tq, dq = TT[msk], DD[msk]
Wt = G.w_of_td(tq, dq)
# A : inverse (g, n, f) dans Delta^2 et A(inverse) = w
gA, nA, fA = G.A_inverse(Wt)
print(f"A : min des coordonnées de l'inverse (g,n,f) = {min(gA.min(), nA.min(), fA.min()):.2e} ; "
      f"|(g+n+f) - 1| max = {np.abs(gA+nA+fA-1).max():.1e} ; |A(A^-1(w)) - w| max = {np.abs(G.A_from_gnf(gA,nA,fA)-Wt).max():.1e}  ({msk.sum()} points)")
G3 = rng.dirichlet(np.ones(3), 200_000)
back = np.stack(G.A_inverse(G.A_from_gnf(G3[:, 0], G3[:, 1], G3[:, 2])), -1)
print(f"A : |A^-1(A(g,n,f)) - (g,n,f)| max sur 200 000 points de Delta^2 = {np.abs(back - G3).max():.1e}  => A : Delta^2 -> triangle bijective")
# B : inverse dans le polygone atteignable, puis B(inverse) = point
t0, d0 = G.unstraighten_td(tq, dq)
ok = (d0 >= G.leik_lower(t0) - 1e-12) & (d0 <= 2 * np.minimum(t0, 1 - t0) + 1e-12)
t1, d1 = G.straighten_td(t0, d0)
print(f"B : préimages dans la zone atteignable de Leik : {ok.mean():.4f} ; |B(B^-1(x)) - x| max = {max(np.abs(t1-tq).max(), np.abs(d1-dq).max()):.1e}")
# antécédents réels dans Delta^4 : pour chaque préimage (t,d), une loi p explicite (théorème 1 : on la construit)
# on vérifie sur un échantillon de cibles qu'on trouve p avec (t(p), d(p)) = (t,d) par recherche dans un grand nuage
Pn = np.concatenate([rng.dirichlet(np.ones(5) * a, 300_000) for a in (.15, .4, 1.0)])
WBn, WAn, WLn = G.B_w(Pn), G.A_w(Pn), G.leik_w(Pn)


def coverage(W, ncell=60):
    """Part des cellules d'une grille ncell x ncell (centres dans le triangle) touchées par au moins un point."""
    tq_, dq_ = G.td_of_w(W)
    i = np.clip((tq_ * ncell).astype(int), 0, ncell - 1); j = np.clip((dq_ * ncell).astype(int), 0, ncell - 1)
    hit = np.zeros((ncell, ncell), bool); hit[i, j] = True
    c = (np.arange(ncell) + .5) / ncell
    CT, CD = np.meshgrid(c, c, indexing="ij")
    tri = CD <= 2 * np.minimum(CT, 1 - CT)
    return hit[tri].mean()


from_counts = None
sys.path.insert(0, G.PROTO)
import regimes as R  # noqa: E402
WC = np.array([R.regime_camps(p) for p in Pn[:300_000]])
print("couverture empirique (900 000 lois Dirichlet 0,15 / 0,4 / 1 ; grille 60x60, centres de cellule dans le triangle) :")
print(f"  Leik brut {coverage(WLn):.3f} | A (camps, min) {coverage(WAn):.3f} | B (redressé) {coverage(WBn):.3f} | "
      f"regime_camps 4fg (variante du rapport worker, 300 000 lois) {coverage(WC):.3f}")

# ---------------------------------------------------------------------------------------------- 5
hdr("V1.5  Points remarquables : poids (w_reject, w_debate, w_adopt) sous Leik brut, A et B")
print(f"{'loi':24s} {'Leik brut':>24s} {'A camps':>24s} {'B redressé':>24s}")
for k, p in PTS.items():
    p = np.array(p, float)
    print(f"{k:24s} {str(np.round(G.leik_w(p), 3)):>24s} {str(np.round(G.A_w(p), 3)):>24s} {str(np.round(G.B_w(p), 3)):>24s}")

# ---------------------------------------------------------------------------------------------- 6
hdr("V1.6  Monotonie (dominance stochastique d'ordre 1) : on monte une masse eps d'un niveau k à k+1")
P = rng.dirichlet(np.ones(5), 100_000)
res = {nm: {"e": [], "wA": [], "wR": [], "zero": []} for nm in ("Leik", "A", "B")}
for k in range(4):
    eps = rng.uniform(0, 1, len(P)) * P[:, k] * 0.5
    Q = P.copy(); Q[:, k] -= eps; Q[:, k + 1] += eps
    for nm, fn in (("Leik", G.leik_w), ("A", G.A_w), ("B", G.B_w)):
        w0, w1 = fn(P), fn(Q)
        de = (w1[:, 2] - w1[:, 0]) - (w0[:, 2] - w0[:, 0])
        res[nm]["e"].append((de < -1e-12).mean()); res[nm]["zero"].append((np.abs(de) < 1e-12).mean())
        res[nm]["wA"].append((w1[:, 2] - w0[:, 2] < -1e-12).mean()); res[nm]["wR"].append((w1[:, 0] - w0[:, 0] > 1e-12).mean())
for nm in res:
    print(f"{nm:5s} : P(e baisse) par pas k->k+1 = {np.round(res[nm]['e'], 4)} ; P(e inchangé) = {np.round(res[nm]['zero'], 3)} ; "
          f"P(w_adopt baisse) = {np.round(res[nm]['wA'], 3)} ; P(w_reject monte) = {np.round(res[nm]['wR'], 3)}")

# ---------------------------------------------------------------------------------------------- 7
hdr("V1.7  Intensité (±1 vs ±2) : déplacement quand on pousse toute l'intensité vers les extrêmes")
P = rng.dirichlet(np.ones(5), 100_000)
Q = P.copy(); Q[:, 0] += Q[:, 1]; Q[:, 1] = 0; Q[:, 4] += Q[:, 3]; Q[:, 3] = 0       # 2->1, 4->5
for nm, fn in (("Leik", G.leik_w), ("A", G.A_w), ("B", G.B_w)):
    dist = np.linalg.norm(G.xy(fn(P)) - G.xy(fn(Q)), axis=1)
    print(f"{nm:5s} : distance écran (côté = 1) médiane {np.median(dist):.3f}, max {dist.max():.3f}")
for nm, fn in (("Leik", G.leik_w), ("A", G.A_w), ("B", G.B_w)):
    a, b = fn(np.array([0, 0, 0, 1., 0])), fn(np.array([0, 0, 0, 0, 1.]))
    print(f"{nm:5s} : unanimité 4 -> {np.round(a,3)}, unanimité 5 -> {np.round(b,3)}, distance {np.linalg.norm(G.xy(a)-G.xy(b)):.3f}")

hdr("V1.8  Effondrements de B : masse Dirichlet envoyée exactement sur un sommet (moustaches) ou sur les côtés hauts")
P = rng.dirichlet(np.ones(5), 1_000_000)
WB = G.B_w(P); WA = G.A_w(P)
vR = np.all(np.abs(WB - [1, 0, 0]) < 1e-9, axis=1); vA = np.all(np.abs(WB - [0, 0, 1]) < 1e-9, axis=1)
t, d = G.tmean(P), G.leik_d(P)
wh = (np.abs(d - 2 * t) < 1e-12) & (t <= 1 / 8 + 1e-12)
print(f"B : P(point = sommet Reject) = {vR.mean():.4f} ; P(= sommet Adopt) = {vA.mean():.4f} ; "
      f"P(moustache gauche : médiane 1 et t <= 1/8) = {wh.mean():.4f}")
print(f"B : P(sur un côté haut, w_reject = 0 ou w_adopt = 0) = {((WB[:,0] < 1e-12) | (WB[:,2] < 1e-12)).mean():.4f}")
print(f"A : P(point = un sommet) = {(WA.max(1) > 1 - 1e-12).mean():.4f} ; P(sur un côté) = {(WA.min(1) < 1e-12).mean():.4f}")
ex = np.array([.875, 0, 0, 0, .125]); ex2 = np.array([.6, .3, 0, 0, .1])
print(f"exemples : 87,5 % « pas du tout » + 12,5 % « tout à fait » -> B {np.round(G.B_w(ex),3)}, A {np.round(G.A_w(ex),3)} ; "
      f"(.6,.3,0,0,.1) -> B {np.round(G.B_w(ex2),3)}, A {np.round(G.A_w(ex2),3)}")

# ---------------------------------------------------------------------------------------------- 9
hdr("V1.9  Densités induites par Dirichlet(1) : formule fermée pour A, comparaison des parts par région")
WL = G.leik_w(P)
# A : densité relative à l'uniforme = 3 w_D (w_D + 2|e|) ; marginale w_D ~ Beta(2,2)
e = WA[:, 2] - WA[:, 0]
from scipy.stats import beta, kstest  # noqa: E402
print(f"A : test KS de w_debate contre Beta(2,2) : stat {kstest(WA[:200000,1], beta(2,2).cdf).statistic:.4f}")
nb = 20
edges = np.linspace(0, 1, nb + 1)
Hh, _, _ = np.histogram2d(WA[:, 1], np.abs(e), bins=[edges, edges])
cw = (edges[:-1] + edges[1:]) / 2
CW, CE = np.meshgrid(cw, cw, indexing="ij")
valid = CE + CW <= 1 - 1 / nb
dens = Hh / len(WA) / (2 * (1 / nb) ** 2)     # densité dans (w_D, e) (aire du triangle = 1 ; |e| replié => x2)
theo = 3 * CW * (CW + 2 * CE)
print(f"A : densité empirique vs 3 w_D (w_D + 2|e|), cellules intérieures : corrélation {np.corrcoef(dens[valid], theo[valid])[0,1]:.4f}, "
      f"écart relatif médian {np.median(np.abs(dens[valid]-theo[valid])/theo[valid]):.3f}")
for nm, W in (("Leik brut", WL), ("A", WA), ("B", WB)):
    c = np.bincount(G.classify_code(W, TAU, DELTA), minlength=4) / len(W)
    print(f"{nm:10s} sous Dirichlet(1), tau={TAU}, delta={DELTA} : debate {c[0]:.3f} adopt {c[1]:.3f} reject {c[2]:.3f} indifferent {c[3]:.3f}")
print(f"aires (uniforme sur le triangle) : debate (1-tau)^2 = {(1-TAU)**2:.3f} ; indifferent 2·delta·tau = {2*DELTA*TAU:.3f} ; "
      f"adopt = reject = {(1-(1-TAU)**2-2*DELTA*TAU)/2:.3f}")
print(f"A : P(debate) théorique = 1 - 3tau^2 + 2tau^3 = {1-3*TAU**2+2*TAU**3:.3f}")
Ppop = G.population(rng, 20000)
for nm, fn in (("Leik brut", G.leik_w), ("A", G.A_w), ("B", G.B_w)):
    c = np.bincount(G.classify_code(fn(Ppop), TAU, DELTA), minlength=4) / len(Ppop)
    print(f"{nm:10s} population synthétique (probit 1-2 camps, 20 000 lois exactes) : debate {c[0]:.3f} adopt {c[1]:.3f} reject {c[2]:.3f} indifferent {c[3]:.3f}")

# ---------------------------------------------------------------------------------------------- 10
hdr("V1.10  Sensibilité : constantes de Lipschitz (écran, côté 1) et bruit d'échantillonnage multinomial")
# Lipschitz empirique par rapport à W1(p,q) = sum |F_p - F_q|
P = rng.dirichlet(np.ones(5), 200_000)
dirn = rng.normal(size=P.shape); dirn -= dirn.mean(1, keepdims=True)
h = 1e-6
Q = P + h * dirn
okq = (Q > 0).all(1)
P2, Q2 = P[okq], Q[okq]
w1 = np.abs(G.cum(P2) - G.cum(Q2)).sum(1)
for nm, fn in (("Leik", G.leik_w), ("A", G.A_w), ("B", G.B_w)):
    r = np.linalg.norm(G.xy(fn(P2)) - G.xy(fn(Q2)), axis=1) / w1
    print(f"{nm:5s} : rapport ‖Δécran‖ / W1(p,q), quantiles 50/95/max = {np.quantile(r,.5):.3f} / {np.quantile(r,.95):.3f} / {r.max():.3f}")
print("bornes théoriques : Leik |Δt| <= W1/4, |Δd| <= W1/2 ; A : |Δ(g,n,f)|_1 <= 2·W1 (g = F2, n = F3 - F2, f = 1 - F3)")
Ppop = G.population(rng, 300)
print(f"{'n':>5s} " + " ".join(f"{nm:>22s}" for nm in ("Leik brut", "A", "B")) + "   (écart-type de la position écran, médiane sur 300 lois ; ×sqrt(n) entre crochets)")
for n in (15, 40, 100, 400):
    row = []
    for fn in (G.leik_w, G.A_w, G.B_w):
        sds = []
        for p in Ppop:
            c = rng.multinomial(n, p, size=400) / n
            X = G.xy(fn(c))
            sds.append(np.sqrt(np.trace(np.cov(X.T))))
        row.append(np.median(sds))
    print(f"{n:5d} " + " ".join(f"{v:12.4f} [{v*np.sqrt(n):.3f}]" for v in row))

# ---------------------------------------------------------------------------------------------- 11
hdr("V1.11  Batterie de cas types (comparaison.txt) : verdict à tau = 0,40, delta = 0,15")
CASES = [("unanimité tout à fait d'accord", [0, 0, 0, 0, 100], "adopt"), ("unanimité pas du tout", [100, 0, 0, 0, 0], "reject"),
         ("unanimité neutre", [0, 0, 100, 0, 0], "indifferent"), ("80 % pour, nuancé", [5, 6, 9, 30, 50], "adopt"),
         ("82 % contre, nuancé", [60, 22, 8, 6, 4], "reject"), ("tous pour, intensité partagée", [0, 0, 0, 50, 50], "adopt"),
         ("tous contre, intensité partagée", [50, 50, 0, 0, 0], "reject"), ("90 % pour", [5, 5, 0, 30, 60], "adopt"),
         ("accord modéré", [0, 10, 20, 50, 20], "adopt"), ("rejet doux", [10, 50, 30, 10, 0], "reject"),
         ("bipolaire aux extrêmes", [50, 0, 0, 0, 50], "debate"), ("bipolaire modéré", [0, 50, 0, 50, 0], "debate"),
         ("60/40 aux extrêmes", [40, 0, 0, 0, 60], "debate"), ("uniforme", [20] * 5, "debate"),
         ("majorité neutre", [10, 10, 60, 10, 10], "indifferent"), ("trimodal 1-3-5", [30, 0, 40, 0, 30], "debate"),
         ("moitié neutre, moitié pour", [0, 0, 50, 25, 25], "adopt"), ("70 pour / 30 contre", [10, 20, 0, 30, 40], "debate")]
score = {"Leik brut": 0, "A": 0, "B": 0}
for nm, c, exp in CASES:
    out = []
    for key, fn in (("Leik brut", G.leik_w), ("A", G.A_w), ("B", G.B_w)):
        v = G.VERDICTS[int(G.classify_code(fn(np.array(c, float)), TAU, DELTA))]
        score[key] += v == exp
        out.append(("✓ " if v == exp else "✗ ") + v)
    print(f"{nm:32s} attendu {exp:12s} | Leik brut {out[0]:15s} | A {out[1]:15s} | B {out[2]:15s}")
print("score :", score, "sur", len(CASES))

# ---------------------------------------------------------------------------------------------- 12
hdr("V1.12  Hybride exploratoire H : débat = 2·min(f,g) (A), position sur le rail = moyenne t ; w = ((1-D)(1-t), D, (1-D)t)")
P = rng.dirichlet(np.ones(5), 200_000)
WH = G.H_w(P)
print(f"couverture empirique (même protocole que V1.4, 900 000 lois) : {coverage(G.H_w(Pn)):.3f}")
tq_, dq_ = G.td_of_w(G.H_w(Pn))
rail = dq_ < 1e-12
print(f"rail : positions atteintes avec w_debate = 0 couvrent [{tq_[rail].min():.3f}, {tq_[rail].max():.3f}] (tout loi à un camp vide)")
for k, p in PTS.items():
    print(f"   {k:24s} H -> {np.round(G.H_w(np.array(p, float)), 3)}")
for k in range(4):
    eps = rng.uniform(0, 1, len(P)) * P[:, k] * 0.5
    Q = P.copy(); Q[:, k] -= eps; Q[:, k + 1] += eps
    w0, w1 = G.H_w(P), G.H_w(Q)
    de = (w1[:, 2] - w1[:, 0]) - (w0[:, 2] - w0[:, 0])
    print(f"H : pas {k+1}->{k+2} : P(e baisse) = {(de < -1e-12).mean():.4f}, baisse max = {max(0, -de.min()):.4f}")
dist = np.linalg.norm(G.xy(G.H_w(np.array([0,0,0,1.,0]))) - G.xy(G.H_w(np.array([0,0,0,0,1.]))))
print(f"H : distance unanimité 4 / unanimité 5 = {dist:.3f}")
sc = 0
for nm, c, exp in CASES:
    v = G.VERDICTS[int(G.classify_code(G.H_w(np.array(c, float)), TAU, DELTA))]
    sc += v == exp
    if v != exp:
        print(f"H : {nm} attendu {exp}, obtenu {v}")
print(f"H : score batterie {sc}/{len(CASES)}")
c = np.bincount(G.classify_code(G.H_w(G.population(rng, 20000)), TAU, DELTA), minlength=4) / 20000
print(f"H population synthétique : debate {c[0]:.3f} adopt {c[1]:.3f} reject {c[2]:.3f} indifferent {c[3]:.3f}")
