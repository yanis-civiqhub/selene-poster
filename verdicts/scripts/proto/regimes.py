"""Prototype : position d'une distribution de Likert à K niveaux dans le triangle
des régimes collectifs (Rejeter / Débattre / Adopter).

Prototype de recherche, pas l'implémentation finale (qui relève de civiqhub-selene).
Dépend seulement de numpy. Aucune donnée réelle.
"""
from __future__ import annotations

import numpy as np

# Sommets à l'écran, orientation de l'esquisse 2 (Débattre en haut à gauche,
# Rejeter en bas à gauche, Adopter à droite). Triangle équilatéral, y vers le haut.
SCREEN = {
    "reject": np.array([0.0, 0.0]),
    "debate": np.array([0.0, 1.0]),
    "adopt": np.array([np.sqrt(3) / 2, 0.5]),
}


def _shares(p) -> np.ndarray:
    p = np.asarray(p, dtype=float)
    if p.ndim != 1 or p.size < 2 or np.any(p < 0) or p.sum() <= 0:
        raise ValueError("p : au moins 2 niveaux, effectifs >= 0, total > 0")
    return p / p.sum()


def cut_shares(p) -> np.ndarray:
    """a_c = part des votes strictement au-dessus du seuil c, pour c = 1..K-1."""
    q = _shares(p)
    return 1.0 - np.cumsum(q)[:-1]


def regime(p, variant: str = "gini") -> np.ndarray:
    """Coordonnées barycentriques (w_reject, w_debate, w_adopt), de somme 1.

    Pour chacun des K-1 seuils « au moins le niveau c+1 ? », a = part au-dessus,
    b = 1 - a. Variante gini : part débattue 4ab (deux votants tirés au hasard sont
    de part et d'autre du seuil avec probabilité 2ab), part tranchée (a-b)^2 donnée
    au camp majoritaire. Variante leik : débattue 2 min(a, b), tranchée |a-b|.
    On moyenne sur les seuils.
    """
    a = cut_shares(p)
    b = 1.0 - a
    if variant == "gini":
        contested = 4 * a * b
        decided = (a - b) ** 2
    elif variant == "leik":
        contested = 2 * np.minimum(a, b)
        decided = np.abs(a - b)
    else:
        raise ValueError(variant)
    w_adopt = np.where(a > b, decided, 0.0).mean()
    w_reject = np.where(a < b, decided, 0.0).mean()
    w_debate = contested.mean()
    return np.array([w_reject, w_debate, w_adopt])


def to_screen(w) -> np.ndarray:
    w = np.asarray(w)
    return w[..., 0:1] * SCREEN["reject"] + w[..., 1:2] * SCREEN["debate"] + w[..., 2:3] * SCREEN["adopt"]


def zone(w, indifference: float = 0.2) -> str:
    """Zone lisible : la plus forte composante, avec un cas « indifférence »
    (consensus sur le milieu de l'échelle : peu de débat, ni adopté ni rejeté)."""
    r, d, a = w
    if d < 0.5 and abs(a - r) < indifference and min(a, r) > 0.25:
        return "indifferent"
    return ["reject", "debate", "adopt"][int(np.argmax(w))]


# ---------- mesures de référence (pour vérifier les identités) ----------

def gini_mean_difference(p) -> float:
    """E|X - Y| pour deux votants indépendants, niveaux codés 1..K."""
    q = _shares(p)
    k = np.arange(q.size)
    return float((q[:, None] * q[None, :] * np.abs(k[:, None] - k[None, :])).sum())


def gini_normalised(p) -> float:
    """GMD / max, le max (K-1)/2 étant atteint par 50/50 aux extrêmes."""
    return gini_mean_difference(p) / ((len(p) - 1) / 2)


def gini_coefficient(p, codes) -> float:
    """Coefficient de Gini « revenus » : GMD / (2 * moyenne). Dépend du codage."""
    q = _shares(p)
    codes = np.asarray(codes, float)
    gmd = (q[:, None] * q[None, :] * np.abs(codes[:, None] - codes[None, :])).sum()
    return float(gmd / (2 * (q * codes).sum()))


def leik(p) -> float:
    a = cut_shares(p)
    return float(2 * np.minimum(a, 1 - a).sum() / (len(p) - 1))


def blair_lacy_l2(p) -> float:
    q = _shares(p)
    F = np.cumsum(q)[:-1]
    return float(((F - 0.5) ** 2).sum() / ((len(p) - 1) / 4))


def mean_position(p) -> float:
    q = _shares(p)
    return float((q * np.arange(q.size)).sum() / (q.size - 1))


def van_der_eijk_agreement(p) -> float:
    """Agreement A de van der Eijk (2001), Quality & Quantity 35:325-341.
    1 = tout le monde au même niveau, 0 = uniforme, -1 = bipolaire 50/50 aux extrêmes.
    Décomposition en couches : on retire successivement la plus petite fréquence
    non nulle sur tous les niveaux encore non nuls."""
    f = _shares(p).copy()
    K = f.size
    total = 0.0
    while True:
        nz = f > 1e-12
        if not nz.any():
            break
        m = f[nz].min()
        pattern = nz.astype(int)
        weight = m * nz.sum()
        total += weight * _layer_agreement(pattern, K)
        f[nz] -= m
    return float(total)


def _layer_agreement(pattern, K: int) -> float:
    S = int(pattern.sum())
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


def n_modes(p, tol: float = 0.0) -> int:
    """Nombre de maxima locaux stricts (plateaux comptés une fois)."""
    q = np.concatenate([[-1.0], _shares(p), [-1.0]])
    modes, i = 0, 1
    while i < len(q) - 1:
        j = i
        while j + 1 < len(q) - 1 and abs(q[j + 1] - q[i]) <= tol:
            j += 1
        if q[i] > q[i - 1] + tol and q[i] > q[j + 1] + tol:
            modes += 1
        i = j + 1
    return modes


def regime_camps(p) -> np.ndarray:
    """Variante « entre camps » (recommandée au 2026-12-02 au soir).

    Débat = 4·f·g, f = part « pour » (niveaux au-dessus du milieu), g = part
    « contre » (niveaux en dessous) : c'est l'écart moyen de Gini normalisé de la
    variable à deux camps, donc 2 × la probabilité que deux votants tirés au
    hasard soient dans des camps opposés. Les neutres et l'intensité intra-camp
    ne créent pas de débat ; l'intensité place le point le long du bord des
    consensus via la moyenne normalisée t : rejeter = (1-D)(1-t), adopter = (1-D)t.
    """
    q = _shares(p)
    m = q.size // 2
    g, f = q[:m].sum(), q[q.size - m:].sum()
    d = 4 * f * g
    t = mean_position(q)
    return np.array([(1 - d) * (1 - t), d, (1 - d) * t])
