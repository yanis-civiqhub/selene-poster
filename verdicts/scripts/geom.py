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
Repère écran (figures) : Debate en haut à gauche, Adopt en haut à droite, Reject en bas.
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

# ------------------------------------------------------------------ couleurs (charte)
DEBATE, ADOPT, REJECT = "#E0456A", "#589874", "#D97858"   # framboise (#FD5074 un cran plus sombre pour le trait)
DEBATE_FILL = "#FD5074"
INDIFF, UNCERTAIN, INK, MUTED, GRID = "#9E9898", "#C9C5C5", "#1F2430", "#7A7F89", "#E6E8EC"
LIKERT = ["#D97858", "#FFA67C", "#E3DEDE", "#4794DF", "#285786"]   # lm2 lm1 l0 l1 l2
VCOL = {"debate": DEBATE_FILL, "adopt": ADOPT, "reject": REJECT, "indifferent": INDIFF, "uncertain": UNCERTAIN}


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


# ------------------------------------------------------------------ repère écran et style
H = np.sqrt(3) / 2
V_D, V_A, V_R = np.array([0.0, H]), np.array([1.0, H]), np.array([0.5, 0.0])


def xy(w):
    w = np.asarray(w)
    return w[..., 0:1] * V_R + w[..., 1:2] * V_D + w[..., 2:3] * V_A


def style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for f in ("Inter-Regular.otf", "Inter-Medium.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"):
        pth = os.path.join("/usr/share/fonts/opentype/inter", f)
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


def draw_frame(ax, labels=True, rail=True, lw=2.0, fs=17):
    ax.plot([V_D[0], V_A[0], V_R[0], V_D[0]], [V_D[1], V_A[1], V_R[1], V_D[1]], color=INK, lw=lw, zorder=5,
            solid_joinstyle="round")
    if rail:   # bord des consensus = rail Likert (couleurs Likert)
        for k in range(5):
            a, b = xy(w_of_td(k / 5, 0)), xy(w_of_td((k + 1) / 5, 0))
            ax.plot([a[0], b[0]], [a[1], b[1]], color=LIKERT[k], lw=7, solid_capstyle="butt", zorder=6)
    if labels:
        ax.text(V_D[0] - .02, V_D[1] + .07, "To debate", ha="left", va="bottom", color=DEBATE, fontsize=fs,
                fontweight="semibold")
        ax.text(V_A[0] + .02, V_A[1] + .07, "To adopt", ha="right", va="bottom", color=ADOPT, fontsize=fs,
                fontweight="semibold")
        ax.text(V_R[0] - .04, V_R[1] - .02, "To reject", ha="right", va="top", color=REJECT, fontsize=fs,
                fontweight="semibold")
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-.12, 1.22); ax.set_ylim(-.13, H + .15)
