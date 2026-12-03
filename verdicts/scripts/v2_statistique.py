"""§ d : cadre statistique. Erreur de verdict selon n, avec / sans état Incertain, bootstrap vs Dirichlet,
influence du prior. Données synthétiques (générateur probit à 1 ou 2 camps). Graine 20261203.
Figures : fig5_erreur_vs_n, fig9_calibration."""
import sys
sys.dont_write_bytecode = True
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import geom as G

rng = np.random.default_rng(G.SEED + 2)
TAU, DELTA, CONF = 0.40, 0.15, 0.80
J, S = 1500, 600
NS = (15, 40, 100, 400)
TRANS = {"A": G.A_w, "B": G.B_w}
TRANS_ALL = {"A": G.A_w, "B": G.B_w, "H": G.H_w}


def hdr(s):
    print("\n" + "=" * 100 + "\n" + s + "\n" + "=" * 100)


def codes_of(fn, X):
    sh = X.shape
    return G.classify_code(fn(X.reshape(-1, 5)), TAU, DELTA).reshape(sh[:-1])


def dirichlet_draws(C, alpha, S):
    g = rng.standard_gamma(C[:, None, :] + alpha, size=(C.shape[0], S, 5))
    return g / g.sum(-1, keepdims=True)


def boot_draws(C, S):
    n = C.sum(1)
    out = np.empty((C.shape[0], S, 5))
    for j in range(C.shape[0]):
        out[j] = rng.multinomial(int(n[j]), C[j] / n[j], size=S) / n[j]
    return out


Ptrue = G.population(rng, J)
hdr(f"V2.1  Erreur de verdict (tau={TAU}, delta={DELTA}, certitude={CONF}) ; J={J} lois vraies, 1 scrutin chacune, S={S} tirages")
print("certitude(v) = part des S tirages (postérieurs ou bootstrap) dont le verdict égale le verdict plug-in v = classify(T(c/n))")
RES = {}
CAL = {}
for tn, fn in TRANS_ALL.items():
    vstar = codes_of(fn, Ptrue)
    for n in NS:
        C = np.array([rng.multinomial(n, p) for p in Ptrue]).astype(float)
        vhat = codes_of(fn, C / n)
        wrong = vhat != vstar
        row = {"err_plain": wrong.mean()}
        certs = {}
        for meth in ("dir05", "dir1", "boot"):
            X = dirichlet_draws(C, .5 if meth == "dir05" else 1.0, S) if meth != "boot" else boot_draws(C, S)
            cd = codes_of(fn, X)
            cert = (cd == vhat[:, None]).mean(1)
            certs[meth] = cert
            shown = cert >= CONF
            row[meth] = dict(cov=shown.mean(), err_shown=wrong[shown].mean() if shown.any() else np.nan,
                             err_total=(wrong & shown).mean(), mean_cert=cert.mean())
            if meth == "dir05":
                probs = np.stack([(cd == k).mean(1) for k in range(4)], 1)
                vmap = probs.argmax(1); pmap = probs.max(1)
                row["map05"] = dict(err_plain=(vmap != vstar).mean(), cov=(pmap >= CONF).mean(),
                                    err_shown=(vmap != vstar)[pmap >= CONF].mean(), disagree=(vmap != vhat).mean())
        row["boot_vs_dir"] = dict(mad=np.abs(certs["boot"] - certs["dir05"]).mean(),
                                  signed=(certs["boot"] - certs["dir05"]).mean(),
                                  decision_diff=((certs["boot"] >= CONF) != (certs["dir05"] >= CONF)).mean(),
                                  dir1_vs_dir05=(certs["dir1"] - certs["dir05"]).mean())
        RES[(tn, n)] = row
        CAL[(tn, n)] = {m: (certs[m], ~wrong) for m in certs}
        # prior : distance écran entre point plug-in et moyenne a posteriori
        for a in (.5, 1.0):
            pm = (C + a) / (n + 5 * a)
            row[f"shift{a}"] = np.median(np.linalg.norm(G.xy(fn(pm)) - G.xy(fn(C / n)), axis=1))
        print(f"\n[{tn}] n={n:3d} : erreur sans Incertain = {row['err_plain']:.3f}")
        for meth, lab in (("dir05", "Dirichlet α=½"), ("dir1", "Dirichlet α=1"), ("boot", "bootstrap")):
            r = row[meth]
            print(f"      avec Incertain ({lab:14s}) : affichés {r['cov']:.3f} (Incertain {1-r['cov']:.3f}) ; "
                  f"erreur parmi affichés {r['err_shown']:.3f} ; erreurs affichées / total {r['err_total']:.3f} ; certitude moyenne {r['mean_cert']:.3f}")
        r = row["map05"]
        print(f"      verdict MAP (α=½) : erreur sans Incertain {r['err_plain']:.3f} ; affichés {r['cov']:.3f} ; erreur parmi affichés {r['err_shown']:.3f} ; "
              f"diffère du plug-in {r['disagree']:.3f}")
        b = row["boot_vs_dir"]
        print(f"      bootstrap - Dirichlet(½) : |Δcertitude| moyen {b['mad']:.3f}, Δ signé {b['signed']:+.3f}, décision affichée/Incertain différente {b['decision_diff']:.3f} ; "
              f"Dirichlet(1) - Dirichlet(½) Δ signé {b['dir1_vs_dir05']:+.3f}")
        print(f"      déplacement médian plug-in -> moyenne a posteriori : α=½ {row['shift0.5']:.4f}, α=1 {row['shift1.0']:.4f} (écran, côté 1)")

hdr("V2.2  Calibration : précision réelle par tranche de certitude (n = 15 et 40)")
bins = [0.0, .5, .6, .7, .8, .9, .95, 1.0001]
for tn in TRANS:
    for n in (15, 40):
        for meth in ("dir05", "dir1", "boot"):
            c, ok = CAL[(tn, n)][meth]
            idx = np.digitize(c, bins) - 1
            parts = []
            ece = 0.0
            for b in range(len(bins) - 1):
                s = idx == b
                if s.sum() >= 10:
                    parts.append(f"[{bins[b]:.2f},{min(bins[b+1],1):.2f}) n={s.sum():4d} cert {c[s].mean():.2f} préc {ok[s].mean():.2f}")
                    ece += s.mean() * abs(c[s].mean() - ok[s].mean())
            print(f"[{tn}] n={n} {meth:5s} ECE={ece:.3f} | " + " | ".join(parts))

# ------------------------------------------------------------------ figures
plt = G.style()
fig, axes = plt.subplots(1, 2, figsize=(15, 6.2), sharey=True)
for ax, tn in zip(axes, TRANS):
    x = np.array(NS)
    ax.plot(x, [RES[(tn, n)]["err_plain"] for n in NS], "-o", color=G.INK, ms=9, label="sans Incertain")
    ax.plot(x, [RES[(tn, n)]["dir05"]["err_shown"] for n in NS], "-o", color=G.GINI_C, ms=9,
            label="avec Incertain, Dirichlet α=½")
    ax.plot(x, [RES[(tn, n)]["boot"]["err_shown"] for n in NS], "--s", color=G.MUTED, ms=8,
            label="avec Incertain, bootstrap")
    for n in NS:
        u = 1 - RES[(tn, n)]["dir05"]["cov"]
        ax.annotate(f"{u:.0%}\nincertains", (n, RES[(tn, n)]["dir05"]["err_shown"]), textcoords="offset points",
                    xytext=(0, -46), ha="center", fontsize=13, color="#1F6E7D")
    ax.set_xscale("log"); ax.set_xticks(x); ax.set_xticklabels([str(v) for v in x]); ax.minorticks_off()
    ax.set_xlabel("votants par proposition (n)")
    ax.set_title({"A": "A · camps pour / neutre / contre", "B": "B · Leik redressé"}[tn], loc="left")
    ax.grid(axis="y", color=G.GRID); ax.set_ylim(-0.03, 0.25)
axes[0].set_ylabel("verdicts faux parmi les affichés")
axes[0].legend(frameon=False, loc="upper right")
fig.suptitle(f"Erreur de verdict et état Incertain (τ = {TAU}, δ = {DELTA}, certitude ≥ {CONF:.0%}) · {J} propositions synthétiques",
             x=0.01, ha="left", fontsize=18)
G.save(fig, "fig5_erreur_vs_n")

fig, axes = plt.subplots(1, 2, figsize=(14, 6.4), sharey=True)
for ax, tn in zip(axes, TRANS):
    for meth, col, lab, ls in (("dir05", G.GINI_C, "Dirichlet α=½", "-"), ("dir1", G.ISO_D, "Dirichlet α=1", "-"),
                               ("boot", G.MUTED, "bootstrap", "--")):
        c, ok = CAL[(tn, 15)][meth]
        edges = np.linspace(0, 1, 11)
        idx = np.clip(np.digitize(c, edges) - 1, 0, 9)
        xs, ys = [], []
        for b in range(10):
            s = idx == b
            if s.sum() >= 15:
                xs.append(c[s].mean()); ys.append(ok[s].mean())
        ax.plot(xs, ys, ls, marker="o", color=col, label=lab, ms=8)
    ax.plot([0, 1], [0, 1], color=G.GRID, lw=2, zorder=0)
    ax.axvline(CONF, color=G.INK, lw=1, ls=":")
    ax.set_xlim(0.2, 1.02); ax.set_ylim(0.2, 1.02)
    ax.set_xlabel("certitude annoncée")
    ax.set_title({"A": "A · n = 15", "B": "B · n = 15"}[tn], loc="left")
axes[0].set_ylabel("part de verdicts justes")
axes[0].legend(frameon=False, loc="upper left")
G.save(fig, "fig9_calibration_n15")
print("\nfigures : fig5_erreur_vs_n, fig9_calibration_n15")
