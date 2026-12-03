"""Relance tout le dossier (graine fixe) et écrit ../resultats.txt.
Usage : depuis un répertoire de travail quelconque, `python <chemin>/run_all.py` (numpy, scipy, matplotlib)."""
import os
import subprocess
import sys
import datetime
import platform

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "docs", "resultats.txt")
SCRIPTS = ["v1_transformations.py", "v2_statistique.py", "v3_decision_autoconfig.py", "figures_geometrie.py"]
import numpy, scipy, matplotlib  # noqa: E401
parts = [f"Dossier mathématique « triangle des verdicts » : sorties numériques\n"
         f"Généré le {datetime.date.today().isoformat()} · Python {platform.python_version()} · numpy {numpy.__version__} · "
         f"scipy {scipy.__version__} · matplotlib {matplotlib.__version__} · graine de base 20261203\n"
         f"Données synthétiques uniquement (aucune appartenance individuelle).\n"]
for s in SCRIPTS:
    r = subprocess.run([sys.executable, "-B", os.path.join(HERE, s)], capture_output=True, text=True)
    parts.append(f"\n\n######## {s} (code retour {r.returncode})\n" + r.stdout + (("\n[stderr]\n" + r.stderr) if r.returncode else ""))
    print(s, r.returncode)
open(OUT, "w").write("".join(parts))
print("écrit", OUT)
