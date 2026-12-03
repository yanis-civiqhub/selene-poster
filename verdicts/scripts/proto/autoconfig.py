"""Suggested configuration for the AI button (precomputed, the front only animates it).

1. Certainty stays at 0.80: the formalisation showed that calling a verdict only when
   it holds in >= 80 % of resamplings divides misclassification by 3 to 4.
2. Debate threshold tau and neutral band delta: natural breaks. tau sits in the middle
   of the widest gap between consecutive debate weights inside [0.30, 0.55], so the
   frontier runs through an empty stretch of the cloud. delta sits in the middle of the
   widest gap of |adopt - reject| among the remaining proposals inside [0.05, 0.25].
   Ties go to the value closest to the defaults (0.40, 0.15).
   3. Minimum votes: a proposal is placed only once its position is sharper than the
   neutral band. Blur = 95 % radius of its resampled positions. Proposals are grouped by
   vote count; minN is the smallest count whose group has a median blur <= delta and
   every larger group too (rounded down to a multiple of 5).
The candidate gaps are kept for the loader animation."""
import json
import numpy as np

CONF = 0.8


def classify(w, tau, delta):
    if w[1] >= tau:
        return 'debate'
    e = w[2] - w[0]
    return 'indifferent' if abs(e) < delta else ('adopt' if e > 0 else 'reject')


def judge(p, tau, delta, conf=CONF):
    base = classify(p['w'], tau, delta)
    cert = np.mean([classify(x, tau, delta) == base for x in p['samples']])
    return base, cert, (base if cert >= conf else 'uncertain')


def _gap(values, lo, hi, default):
    v = np.sort(np.concatenate([np.asarray(values, float), [lo, hi]]))
    v = v[(v >= lo) & (v <= hi)]
    cands = [((b - a), (a + b) / 2) for a, b in zip(v[:-1], v[1:])]
    width, mid = max(cands, key=lambda c: (round(c[0], 4), -abs(c[1] - default)))
    return round(float(mid), 2), [[round(float(m), 3), round(float(w), 3)] for w, m in cands]


def suggest(data):
    W = np.array([p['w'] for p in data])
    tau, scan_t = _gap(W[:, 1], 0.30, 0.55, 0.40)
    rest = W[W[:, 1] < tau]
    delta, scan_d = _gap(np.abs(rest[:, 2] - rest[:, 0]), 0.05, 0.25, 0.15)
    blur = {}
    for p in data:
        blur.setdefault(p['n'], []).append(2 * float(np.sqrt(max(np.linalg.eigvalsh(np.array(p['cov']))))))
    ns = sorted(blur)
    ok = [float(np.median(blur[n])) <= delta for n in ns]
    min_n = ns[-1]
    for i, n in enumerate(ns):
        if all(ok[i:]):
            min_n = n
            break
    min_n = int(min_n // 5 * 5) if min_n > ns[0] else 0
    blur_by_n = [[n, round(float(np.median(blur[n])), 3)] for n in ns]
    js = [judge(p, tau, delta) for p in data if p['n'] >= min_n]
    counts = {v: sum(j[2] == v for j in js) for v in ('debate', 'adopt', 'reject', 'indifferent', 'uncertain')}
    return {'tau': tau, 'delta': delta, 'conf': CONF, 'minN': min_n, 'counts': counts,
            'meanCert': round(float(np.mean([j[1] for j in js])), 3), 'blurByN': blur_by_n, 'scanTau': scan_t, 'scanDelta': scan_d}


if __name__ == '__main__':
    data = json.load(open('data.json'))
    s = suggest(data)
    json.dump(s, open('auto.json', 'w'))
    print({k: v for k, v in s.items() if not k.startswith('scan')})
