"""Straightening transform: maps the reachable region of the Leik triangle at K=5
(triangle minus the 4 notches on the consensus edge) onto the full triangle.

Coordinates (t, d): t = mean position in [0,1], d = Leik dispersion (= w_debate).
The reachable set is the polygon D=(1/2,1), P1, U2, P3, U3, P5, U4, P7 where the
U_k = (k/4, 0) are the unanimities on levels 2..4 and the P = ((2k+1)/8, 1/4) are the
splits between two adjacent levels (notch peaks). Two measure-zero whiskers (mixtures
of one pole with a few votes on the opposite pole) run from P1 to R and from P7 to A.

The map is piecewise affine on the fan of triangles (D, S_i, S_i+1): the bottom chain
goes to the consensus edge, keeping each unanimity at its Likert position (1/4, 1/2,
3/4) and sending the outer splits (half 1 / half 2, half 4 / half 5) to the vertices.
It is a bijection between the reachable polygon and the triangle; the whiskers collapse
onto their vertex. t order and the order of d along each ray from D are preserved."""
import numpy as np

D = np.array([0.5, 1.0])
S = np.array([[1/8, 1/4], [1/4, 0], [3/8, 1/4], [1/2, 0], [5/8, 1/4], [3/4, 0], [7/8, 1/4]])
T = np.array([[0, 0], [1/4, 0], [3/8, 0], [1/2, 0], [5/8, 0], [3/4, 0], [1, 0]], float)


def _bary(p, a, b, c):
    m = np.array([[a[0] - c[0], b[0] - c[0]], [a[1] - c[1], b[1] - c[1]]])
    l1, l2 = np.linalg.solve(m, p - c)
    return np.array([l1, l2, 1 - l1 - l2])


def straighten_td(t, d):
    p = np.array([t, d])
    best = None
    for i in range(len(S) - 1):
        lam = _bary(p, D, S[i], S[i + 1])
        if best is None or lam.min() > best[1].min():
            best = (i, lam)
    i, lam = best
    lam = np.clip(lam, 0, None); lam /= lam.sum()
    q = lam[0] * D + lam[1] * T[i] + lam[2] * T[i + 1]
    return q


def straighten(w):
    """(w_reject, w_debate, w_adopt) -> straightened weights."""
    r, d, a = w
    t = (a - r + 1) / 2
    tq, dq = straighten_td(t, d)
    e = 2 * tq - 1
    return np.array([(1 - dq - e) / 2, dq, (1 - dq + e) / 2])


if __name__ == "__main__":
    import sys; sys.path.insert(0, '/mnt/project-files/regimes-collectifs'); import regimes as R
    for name, c in [("unanimous 1", [1,0,0,0,0]), ("half 1/2", [1,1,0,0,0]), ("unanimous 2", [0,1,0,0,0]),
                    ("unanimous 3", [0,0,1,0,0]), ("bipolar 1/5", [1,0,0,0,1]), ("90/10 1&5", [9,0,0,0,1]),
                    ("uniform", [1,1,1,1,1]), ("unanimous 5", [0,0,0,0,1]), ("half 4/5", [0,0,0,1,1])]:
        w = R.regime(c, 'leik'); print(f"{name:12s} {np.round(w,3)} -> {np.round(straighten(w),3)}")
    rng = np.random.default_rng(1); P = rng.dirichlet(np.ones(5), 20000)
    W = np.array([straighten(R.regime(p, 'leik')) for p in P])
    print("min weight", W.min().round(4), "share near consensus edge d<.05:", (W[:,1] < .05).mean().round(3))
