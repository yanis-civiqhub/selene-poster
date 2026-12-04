"""Géométrie commune du dossier mathématique « triangle des verdicts » (K = 5).

Données synthétiques uniquement. numpy + scipy (loi normale) + matplotlib pour les figures.
Conventions :
  p = (p1..p5) histogramme normalisé, niveaux 1..5 ; F_c = p1+..+p_c (c = 1..4) ;
  t = sum (k-1) p_k / 4 (moyenne normalisée) ; poids barycentriques w = (w_reject, w_debate, w_adopt) ;
  e = w_adopt - w_reject.
Transformations :
  leik_w : triangle de Leik brut (avec encoches) ;
  A_w    : camps pour / neutre / contre (proposition « trois camps », gen2.py) ;
  B_w    : Leik redressé (straighten.py), réécrit ici en version vectorisée et vérifié
           contre l'original.
Repère écran (figures) : pyramide. To debate au sommet, To reject en bas à gauche, To adopt en bas à droite ;
l'axe Likert (rail du consensus) est la base, de gauche à droite, du niveau 1 au niveau 5.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as Fr

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIG = os.path.join(ROOT, "figures")
PROTO = os.path.join(HERE, "proto")
SEED = 20261203
K, M = 5, 4

# ------------------------------------------------------------------ couleurs (palette de marque SELENE)
# Thème carbone et blanc ; les teintes viennent de la palette de marque (selene-web, design-system/tokens/source/brand.json).
# Verdicts, comme les jetons de l'interface : To debate = accent-violet, To reject = likert-lm2 (« pas du tout d'accord »),
# To adopt = likert-l2 (« tout à fait d'accord »). Ces trois teintes sont réservées aux verdicts.
DEBATE, ADOPT, REJECT = "#7637BD", "#285786", "#D97858"        # traits, points : violet-600, likert-l2, likert-lm2
DEBATE_FILL = "#8B4BD3"                                         # aplats : accent-violet-500 (verdict-debate)
DEBATE_TXT, ADOPT_TXT, REJECT_TXT = "#622C9E", "#285786", "#861D14"   # texte : violet-700, likert-l2, accent-red-900
UNCERTAIN_TXT = "#666666"                                       # neutral-600
INDIFF, UNCERTAIN, INK, MUTED, GRID = "#999999", "#E3DEDE", "#141414", "#666666", "#E5E5E5"   # neutral-400, likert-l0, ink, 600, 300
OFF = "#CCCCCC"                                                 # barres hors budget (noir à 20 %)
CARBON, CARBON2 = "#1F1F1E", "#333333"                         # neutral-carbon, neutral-800 : le thème du poster
LIKERT = ["#D97858", "#FFA67C", "#E3DEDE", "#4794DF", "#285786"]   # lm2 lm1 l0 l1 l2
VCOL = {"debate": DEBATE_FILL, "adopt": ADOPT, "reject": REJECT, "indifferent": INDIFF, "uncertain": UNCERTAIN}
# Mesures : quatre nuances de carbone, de la plus sombre (Leik, mesure par défaut) à la plus claire, toujours cernées
# de carbone et toujours nommées. La couleur reste réservée aux votes (Likert) et aux verdicts.
LEIK_C, GINI_C, TW_C, VDE_C = CARBON, "#666666", "#A6A6A6", "#D9D9D9"
MEAS_EDGE = CARBON
VAR_C, ISO_T, ISO_D = "#999999", "#666666", "#A6A6A6"
# Densité (séquentielle, neutre) : ne se confond avec aucun verdict
DENS_COLORS = ["#FAFAFA", "#E5E5E5", "#B0B0B0", "#666666", "#333333", "#141414"]


# ------------------------------------------------------------------ bases
def shares(p):
    p = np.asarray(p, float)
    return p / p.sum(axis=-1, keepdims=True)


def cum(p):
    return np.cumsum(shares(p), axis=-1)[..., :-1]


def tmean(p):
    q = shares(p)
    return (q * np.arange(K)).sum(-1) / (K - 1)


def leik_d(p):
    F = cum(p)
    return 2 * np.minimum(F, 1 - F).mean(-1)


def gini_d(p):
    """Écart moyen de Gini normalisé = 1 - l2 Blair-Lacy = IOV Berry-Mielke = Leti (ordinal)."""
    F = cum(p)
    return 4 * (F * (1 - F)).mean(-1)

def tw_d(p):
    """Dissensus de Tastle-Wierman (2007) : -Σ p_i log2(1 - |i - μ| / (K - 1)), écart à la moyenne, coût logarithmique."""
    p = np.asarray(p, float)
    K = p.shape[-1]
    x = np.arange(1, K + 1)
    mu = (p * x).sum(-1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        lg = np.log2(1 - np.abs(x - mu) / (K - 1))
        return -np.where(p > 0, p * lg, 0.0).sum(-1)


def _vde_layer(V):
    from itertools import combinations
    K, S = len(V), int(sum(V))
    if S == 1:
        return 1.0
    if S == K:
        return 0.0
    tu = tdu = 0
    for i, j, k in combinations(range(K), 3):
        t = (V[i], V[j], V[k])
        if t in ((1, 1, 0), (0, 1, 1)):
            tu += 1
        elif t == (1, 0, 1):
            tdu += 1
    u = 1.0 if tu + tdu == 0 else ((K - 2) * tu - (K - 1) * tdu) / ((K - 2) * (tu + tdu))
    return u * (1 - (S - 1) / (K - 1))


def vde_d(p):
    """Dissensus de van der Eijk (2001) : (1 - A) / 2, A = accord par couches (unimodalité des couches plates)."""
    f = np.array(p, float).copy()
    tot, A = f.sum(), 0.0
    while f.max() > 1e-12:
        V = (f > 1e-12).astype(int)
        m = f[f > 1e-12].min()
        A += m * V.sum() / tot * _vde_layer(list(V))
        f = f - m * V
        f[f < 1e-12] = 0
    return (1 - A) / 2



def iqv(p):
    """IQV (Gini-Simpson normalisé) : NOMINAL, ignore l'ordre des niveaux."""
    q = shares(p)
    return (1 - (q ** 2).sum(-1)) * K / (K - 1)


def var_norm(p):
    q = shares(p)
    x = np.arange(K)
    mu = (q * x).sum(-1, keepdims=True)
    return 4 * (q * (x - mu) ** 2).sum(-1) / (K - 1) ** 2


def tastle_wierman_dissent(p):
    """1 - Cns, Cns = 1 + sum p_k log2(1 - |X_k - mu| / (K-1))."""
    q = shares(p)
    x = np.arange(K)
    mu = (q * x).sum(-1, keepdims=True)
    arg = 1 - np.abs(x - mu) / (K - 1)
    with np.errstate(divide="ignore", invalid="ignore"):
        v = np.where(q > 0, q * np.log2(np.clip(arg, 1e-300, None)), 0.0)
    return -v.sum(-1)


def _layer_agreement(pattern):
    S = int(sum(pattern))
    if S == 1:
        return 1.0
    TU = TDU = 0
    for i in range(K - 2):
        for j in range(i + 1, K - 1):
            for k in range(j + 1, K):
                tri = (pattern[i], pattern[j], pattern[k])
                if tri == (1, 0, 1):
                    TDU += 1
                elif tri in ((1, 1, 0), (0, 1, 1)):
                    TU += 1
    U = 1.0 if TU + TDU == 0 else ((K - 2) * TU - (K - 1) * TDU) / ((K - 2) * (TU + TDU))
    return U * (1 - (S - 1) / (K - 1))


def vde_agreement(p):
    """Agreement A de van der Eijk (2001) : 1 unanimité, 0 uniforme, -1 bipolaire 1/5."""
    f = shares(p).astype(float).copy()
    total = 0.0
    while True:
        nz = f > 1e-12
        if not nz.any():
            return total
        m = f[nz].min()
        total += m * nz.sum() * _layer_agreement(nz.astype(int))
        f[nz] -= m


def esteban_ray(p, alpha=1.6):
    q = np.atleast_2d(shares(p))
    x = np.arange(K)
    Mx = np.abs(x[:, None] - x[None, :])
    v = np.einsum("ni,nj,ij->n", q ** (1 + alpha), q, Mx)
    b = np.zeros(K); b[0] = b[-1] = .5
    out = v / float((b ** (1 + alpha)) @ Mx @ b)
    return out if np.ndim(p) > 1 else float(out[0])


# ------------------------------------------------------------------ triangle de Leik brut
def leik_w(p):
    t, d = tmean(p), leik_d(p)
    return np.stack([1 - t - d / 2, d, t - d / 2], -1)


def td_of_w(w):
    w = np.asarray(w)
    return (w[..., 2] - w[..., 0] + 1) / 2, w[..., 1]


def w_of_td(t, d):
    e = 2 * np.asarray(t) - 1
    d = np.asarray(d)
    return np.stack([(1 - d - e) / 2, d, (1 - d + e) / 2], -1)


def leik_lower(t):
    """Bord bas (encoches) du théorème d'image pour Leik à K = 5 : (1/4)·2min({4(1-t)}, 1-{.})."""
    u = np.mod(4 * (1 - np.asarray(t, float)), 1.0)
    return 2 * np.minimum(u, 1 - u) / 4


# ------------------------------------------------------------------ transformation A (camps)
def camps(p):
    q = shares(p)
    return q[..., 0] + q[..., 1], q[..., 2], q[..., 3] + q[..., 4]   # g (contre), n, f (pour)


def A_from_gnf(g, n, f):
    m = np.minimum(f, g)
    return np.stack([g - m + n / 2, 2 * m, f - m + n / 2], -1)


def A_w(p):
    return A_from_gnf(*camps(p))


def H_w(p):
    """Hybride exploratoire (non demandé, proposé ici) : débat = 2·min(f,g) comme A, reste réparti selon la
    moyenne t comme regime_camps : ((1-D)(1-t), D, (1-D)t)."""
    g, n, f = camps(p)
    D = 2 * np.minimum(f, g)
    t = tmean(p)
    return np.stack([(1 - D) * (1 - t), D, (1 - D) * t], -1)


def A_inverse(w):
    """Inverse explicite triangle -> Delta^2 des camps : (g, n, f)."""
    w = np.asarray(w)
    wR, wD, wA = w[..., 0], w[..., 1], w[..., 2]
    e = wA - wR
    g = np.where(e >= 0, wD / 2, wD / 2 - e)
    f = np.where(e >= 0, wD / 2 + e, wD / 2)
    n = np.where(e >= 0, 2 * wR, 2 * wA)
    return g, n, f


# ------------------------------------------------------------------ transformation B (Leik redressé)
DPT = np.array([0.5, 1.0])
S = np.array([[1/8, 1/4], [1/4, 0], [3/8, 1/4], [1/2, 0], [5/8, 1/4], [3/4, 0], [7/8, 1/4]])
T = np.array([[0, 0], [1/4, 0], [3/8, 0], [1/2, 0], [5/8, 0], [3/4, 0], [1, 0]], float)
NPIECE = len(S) - 1
S_FR = [(Fr(1, 8), Fr(1, 4)), (Fr(1, 4), Fr(0)), (Fr(3, 8), Fr(1, 4)), (Fr(1, 2), Fr(0)),
        (Fr(5, 8), Fr(1, 4)), (Fr(3, 4), Fr(0)), (Fr(7, 8), Fr(1, 4))]
T_FR = [(Fr(0), Fr(0)), (Fr(1, 4), Fr(0)), (Fr(3, 8), Fr(0)), (Fr(1, 2), Fr(0)), (Fr(5, 8), Fr(0)),
        (Fr(3, 4), Fr(0)), (Fr(1), Fr(0))]
D_FR = (Fr(1, 2), Fr(1))


def _bary_mats(P):
    """Pour chaque pièce i, matrice inverse donnant (l1, l2) de x - P[i+1]... via le sommet c = P[i+1]."""
    mats = []
    for i in range(NPIECE):
        a, b, c = DPT, P[i], P[i + 1]
        m = np.array([[a[0] - c[0], b[0] - c[0]], [a[1] - c[1], b[1] - c[1]]])
        mats.append((np.linalg.inv(m), c))
    return mats


_MS, _MT = _bary_mats(S), _bary_mats(T)


def _fan_map(t, d, src_mats, dst):
    t = np.asarray(t, float); d = np.asarray(d, float)
    X = np.stack([t, d], -1).reshape(-1, 2)
    lams = []
    for inv, c in src_mats:
        l12 = (X - c) @ inv.T
        lams.append(np.column_stack([l12, 1 - l12.sum(1)]))
    lams = np.stack(lams, 1)                              # (N, piece, 3)
    i = np.argmax(lams.min(-1), axis=1)                   # 1re pièce au meilleur min (même règle que straighten.py)
    lam = np.clip(lams[np.arange(len(X)), i], 0, None)
    lam /= lam.sum(1, keepdims=True)
    q = lam[:, 0:1] * DPT + lam[:, 1:2] * dst[i] + lam[:, 2:3] * dst[i + 1]
    return q[:, 0].reshape(t.shape), q[:, 1].reshape(t.shape), i.reshape(t.shape)


def straighten_td(t, d):
    tq, dq, _ = _fan_map(t, d, _MS, T)
    return tq, dq


def piece_of(t, d):
    return _fan_map(t, d, _MS, T)[2]


def unstraighten_td(tq, dq):
    """Inverse de B sur le triangle : (tq, dq) -> point du polygone atteignable."""
    t, d, _ = _fan_map(tq, dq, _MT, S)
    return t, d


def B_w(p):
    tq, dq = straighten_td(tmean(p), leik_d(p))
    return w_of_td(tq, dq)


def B_affine_pieces():
    """Pour chaque pièce i : (t', d') = M_i (t, d) + c_i, en fractions exactes."""
    out = []
    for i in range(NPIECE):
        src = [D_FR, S_FR[i], S_FR[i + 1]]
        dst = [D_FR, T_FR[i], T_FR[i + 1]]
        # résoudre M (3 équations par coordonnée) : [t d 1] . [a b c] = t'
        rows = [[s[0], s[1], Fr(1)] for s in src]
        coef = []
        for k in range(2):
            rhs = [q[k] for q in dst]
            coef.append(_solve3(rows, rhs))
        out.append(coef)   # coef[k] = (a, b, c) : coord_k' = a t + b d + c
    return out


def _solve3(A, b):
    A = [row[:] + [bb] for row, bb in zip(A, b)]
    n = 3
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        for r in range(n):
            if r != col and A[r][col] != 0:
                fct = A[r][col] / A[col][col]
                A[r] = [x - fct * y for x, y in zip(A[r], A[col])]
    return [A[i][n] / A[i][i] for i in range(n)]


# ------------------------------------------------------------------ règle de verdict (autoconfig.py)
VERDICTS = ["debate", "adopt", "reject", "indifferent"]
VCODE = {v: i for i, v in enumerate(VERDICTS)}


def classify_code(w, tau, delta):
    """Vectorisé : 0 debate, 1 adopt, 2 reject, 3 indifferent (mêmes inégalités que autoconfig.classify)."""
    w = np.asarray(w)
    e = w[..., 2] - w[..., 0]
    out = np.where(e > 0, 1, 2)
    out = np.where(np.abs(e) < delta, 3, out)
    out = np.where(w[..., 1] >= tau, 0, out)
    return out


# ------------------------------------------------------------------ règle des trois disques (interface, selene-web)
POLES = ["debate", "adopt", "reject"]


def pole_dist(w):
    """Distances euclidiennes (ρ_D, ρ_A, ρ_R) du point de poids w = (w_R, w_D, w_A) aux trois sommets du triangle
    équilatéral de côté 1 : ρ_D² = w_R² + w_R·w_A + w_A², et de même par permutation (angle de 60° entre deux côtés)."""
    w = np.asarray(w, float)
    wr, wd, wa = w[..., 0], w[..., 1], w[..., 2]
    return np.stack([np.sqrt(wr ** 2 + wr * wa + wa ** 2), np.sqrt(wr ** 2 + wr * wd + wd ** 2),
                     np.sqrt(wa ** 2 + wa * wd + wd ** 2)], -1)


def disc_power(w, r_d, r_c):
    """Puissance du point par rapport à chaque cercle : π_k = ρ_k² − r_k², avec r_A = r_R = r_c. Négative dans le disque."""
    return pole_dist(w) ** 2 - np.array([r_d, r_c, r_c]) ** 2


def classify_discs(w, r_d, r_c):
    """Règle de l'interface (verdict-frame.ts, classifyPoint) : parmi les disques qui contiennent le point, celui de plus
    petite puissance ; hors de tout disque, « uncertain ». Deux disques qui se coupent sont départagés par leur corde."""
    pw = disc_power(w, r_d, r_c)
    k = pw.argmin(-1)
    return np.where(pw.min(-1) <= 1e-9, np.array(POLES)[k], "uncertain")


# ------------------------------------------------------------------ générateur synthétique
THR = np.array([-1.5, -0.5, 0.5, 1.5])


def probit_probs(mu, sig):
    from scipy.stats import norm
    z = np.r_[-np.inf, THR, np.inf]
    return np.diff(norm.cdf((z - mu) / sig))


def population(rng, n_props=2000, p_two=0.35):
    """Probit ordonné à un ou deux camps (repris de formalisation/common.population)."""
    out = []
    for _ in range(n_props):
        p = probit_probs(rng.normal(0, 1.3), rng.uniform(.4, 2.0))
        if rng.random() < p_two:
            q = probit_probs(rng.normal(0, 1.3), rng.uniform(.4, 1.5))
            a = rng.uniform(.2, .8)
            p = (1 - a) * p + a * q
        out.append(p / p.sum())
    return np.array(out)


def gini_w(p):
    """Triangle « Gini par seuils » (vectorisé) : par seuil, 4F(1-F) au débat, (1-2F)^2 au camp majoritaire du seuil."""
    F = cum(p)
    a, b = 1 - F, F
    contested, decided = 4 * a * b, (a - b) ** 2
    wA = np.where(a > b, decided, 0).mean(-1)
    wR = np.where(a < b, decided, 0).mean(-1)
    return np.stack([wR, contested.mean(-1), wA], -1)


# ------------------------------------------------------------------ repère écran et style
H = np.sqrt(3) / 2
V_R, V_A, V_D = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([0.5, H])   # pyramide


def xy(w):
    w = np.asarray(w)
    return w[..., 0:1] * V_R + w[..., 1:2] * V_D + w[..., 2:3] * V_A


DISP = ["Bricolage Poster Bold", "Inter"]          # titres et sous-titres dans les figures (Bricolage Grotesque, repli Inter)
DISPX = ["Bricolage Poster ExtraBold", "Inter"]


def style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for f in ("Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"):
        pth = os.path.join("/usr/share/fonts/opentype/inter", f)
        if os.path.exists(pth):
            font_manager.fontManager.addfont(pth)
    ttf_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "ttf")
    for f in ("BricolageGrotesque-Bold-opsz36.ttf", "BricolageGrotesque-ExtraBold-opsz36.ttf"):
        pth = os.path.join(ttf_dir, f)
        if os.path.exists(pth):
            font_manager.fontManager.addfont(pth)
    fams = {f.name for f in font_manager.fontManager.ttflist}
    plt.rcParams.update({
        "font.family": "Inter" if "Inter" in fams else "DejaVu Sans",
        "font.size": 17, "axes.titlesize": 20, "axes.titleweight": "semibold", "axes.labelsize": 17,
        "legend.fontsize": 15, "xtick.labelsize": 15, "ytick.labelsize": 15,
        "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED,
        "axes.labelcolor": INK, "text.color": INK, "xtick.color": INK, "ytick.color": INK,
        "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
        "svg.fonttype": "none", "savefig.bbox": "tight", "savefig.pad_inches": 0.25, "lines.linewidth": 2.4})
    return plt


def save(fig, name, sub="dossier"):
    d = os.path.join(FIG, sub) if sub else FIG
    os.makedirs(d, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(d, f"{name}.{ext}"), dpi=200 if ext == "png" else None)


def draw_frame(ax, labels=True, rail=True, lw=2.0, fs=17, lab_y=-.06):
    ax.plot([V_R[0], V_A[0], V_D[0], V_R[0]], [V_R[1], V_A[1], V_D[1], V_R[1]], color=INK, lw=lw, zorder=5,
            solid_joinstyle="round")
    if rail:   # base = rail des consensus = axe Likert (couleurs Likert), de gauche à droite
        for k in range(5):
            a, b = xy(w_of_td(k / 5, 0)), xy(w_of_td((k + 1) / 5, 0))
            ax.plot([a[0], b[0]], [a[1], b[1]], color=LIKERT[k], lw=7, solid_capstyle="butt", zorder=6)
    if labels:
        ax.text(V_D[0], V_D[1] + .05, "To debate", ha="center", va="bottom", color=DEBATE_TXT, fontsize=fs,
                fontweight="semibold")
        ax.text(V_A[0] + .02, lab_y, "To adopt", ha="right", va="top", color=ADOPT_TXT, fontsize=fs,
                fontweight="semibold")
        ax.text(V_R[0] - .02, lab_y, "To reject", ha="left", va="top", color=REJECT_TXT, fontsize=fs,
                fontweight="semibold")
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-.12, 1.12); ax.set_ylim(min(-.2, lab_y - .08), H + .17)


# ------------------------------------------------------------------ redressement générique vers le triangle (K = 5)
def _frac(t, K=5):
    s = np.asarray(t, float) * (K - 1)
    return s - np.floor(np.minimum(s, K - 1 - 1e-12))


def _h2(u):
    u = np.clip(np.asarray(u, float), 1e-15, 1 - 1e-15)
    return -(u * np.log2(u) + (1 - u) * np.log2(1 - u))


_VDE_LO = None


def vde_lower(t, N=40, bins=160):
    """Enveloppe basse numérique de van der Eijk : minimum sur la grille des histogrammes au pas 1/N (K = 5),
    par tranches de t de largeur 1/bins, mise en cache dans vde_lower.npy."""
    global _VDE_LO
    if _VDE_LO is None:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vde_lower.npy")
        if os.path.exists(path):
            _VDE_LO = np.load(path)
        else:
            import itertools
            P = np.array([[a, b, c, e, N - a - b - c - e] for a, b, c, e in itertools.product(range(N + 1), repeat=4)
                          if a + b + c + e <= N], float) / N
            tt = tmean(P)
            v = np.array([vde_d(p) for p in P])
            k = np.round(tt * bins).astype(int)
            lo = np.full(bins + 1, np.inf)
            np.minimum.at(lo, k, v)
            lo = np.minimum(lo, np.minimum(np.r_[lo[1:], np.inf], np.r_[np.inf, lo[:-1]]))
            _VDE_LO = lo
            np.save(path, lo)
    tq = np.asarray(t, float)
    return np.interp(tq, np.linspace(0, 1, len(_VDE_LO)), _VDE_LO)


def bounds(measure, t, K=5):
    """Bornes (l, u) du domaine {(t, d)} d'une mesure : bord bas = mélanges de deux niveaux voisins
    (démontré pour leik et gini, vérifié sur grille pour tw et vde) ; bord haut démontré pour leik, gini, tw."""
    t = np.asarray(t, float)
    x = _frac(t, K)
    m = np.minimum(x, 1 - x)
    if measure == "leik":
        return 2 / (K - 1) * m, 2 * np.minimum(t, 1 - t)
    if measure == "gini":
        return 4 / (K - 1) * x * (1 - x), 4 * t * (1 - t)
    if measure == "tw":
        lo = -(1 - x) * np.log2(1 - x / (K - 1)) - x * np.log2(1 - (1 - x) / (K - 1))
        return lo, _h2(t)
    if measure == "vde":
        return np.minimum(m / (K - 1), vde_lower(t)), 2 * np.minimum(t, 1 - t)
    raise ValueError(measure)


DISSENSUS = {"leik": leik_d, "gini": gini_d, "tw": tw_d}


def dissensus(p, measure):
    if measure == "vde":
        p = np.atleast_2d(p)
        return np.array([vde_d(q) for q in p])
    return DISSENSUS[measure](np.atleast_2d(p))


def to_screen(t, d, measure):
    """d' = 2 min(t, 1-t) (d - l) / (u - l), w = (1 - t - d'/2, d', t - d'/2). t inchangé, d' croissant en d."""
    t = np.asarray(t, float)
    lo, up = bounds(measure, t)
    span = up - lo
    dh = np.where(span > 1e-9, (np.asarray(d, float) - lo) / np.where(span > 1e-9, span, 1), 0.0)
    dp = 2 * np.minimum(t, 1 - t) * np.clip(dh, 0, 1)
    return np.stack([1 - t - dp / 2, dp, t - dp / 2], -1)
