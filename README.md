# selene-poster

Poster A0 de SELENE, « A framework for continuous and scalable co-clustering », préparé
pour les Adopt AI Hackathons 2026 (Grand Palais, Paris). Il transpose le gabarit du
poster du projet PGM : même grille, couleur primaire carbone de CiviqHub, visuel Adopt AI
dans le bandeau, et des illustrations calculées avec le moteur `civiqhub-selene` à la
place des cas DREES et HCE.

<img width="1016" height="720" alt="image" src="https://github.com/user-attachments/assets/c45ec9e8-6c26-412c-8acb-d184ff413e18" />

## État

Version 0.1 du 26 novembre 2026. Les quatre colonnes et le bandeau bas sont rédigés.
Toutes les illustrations portent sur des collectifs synthétiques à vérité plantée : le
poster le dit dans chaque bloc et dans ses limites.

## Poster « triangle des verdicts »

Un second poster, sur le calcul du triangle des verdicts (transport ordinal, Leik et Gini, géométrie du biais, auto-configuration), vit dans [`verdicts/`](verdicts/README.md) : `poster.html`, `poster.pdf`, figures, scripts et dossier mathématique.

## Compiler

```bash
latexmk -pdf poster.tex
```

Il faut une distribution TeX avec `latexmk`, `tikzposter`, `helvet`, `listings`,
`tabularx`, `booktabs` et `enumitem`. Le format est A0 paysage, corps 20 pt.

## Structure

| Chemin | Contenu |
| --- | --- |
| `poster.tex` | Fichier principal : titre, sous-titre, auteurs, colonnes, réglages `\drafttag` et `\casefigureheight` |
| `style/poster-style.tex` | Couleurs (primaire `carbon`, #171717), styles tikzposter, bandeau et visuel Adopt AI, macros, notations |
| `sections/` | Un fichier par bloc, préfixé par sa colonne (`c1_` à `c4_`) ; `c5_` pour le bandeau bas |
| `figures/` | Schémas TikZ : modèles graphiques, matrice schématique, pipeline, moteur |
| `figures/gen/` | Figures calculées, écrites par `experiments/figures.py` |
| `figures/logos/` | Image Adopt AI fournie, version détourée pour le bandeau et script qui la produit |
| `snippets/quickstart.py` | Extrait de code du bloc sur le moteur, exécuté contre le moteur |
| `experiments/` | `collectives.py` (données synthétiques), `compute.py` (calculs), `figures.py` (figures et nombres) |
| `results/` | Agrégats des calculs (`*.json`) et `numbers.tex`, les nombres que le poster imprime |

## Réglages

| Réglage | Où | Effet |
| --- | --- | --- |
| `\drafttag` | `poster.tex` | Mention de brouillon en fin de bandeau bas. La vider (`\newcommand{\drafttag}{}`) pour l'export final |
| `\casefigureheight` | `poster.tex` | Hauteur des figures des deux illustrations (182,5 mm) ; les colonnes sont équilibrées pour cette valeur, et `WIDE` dans `experiments/figures.py` doit la suivre |
| `\logoreserve`, `\logobleed`, `\logoinset` | `style/poster-style.tex` | Place réservée au visuel Adopt AI, dépassement en hauteur, décalage vers le bord droit |
| `carbon` | `style/poster-style.tex` | Couleur primaire : bandeau, titres de bloc, intertitres |

## Reproduire les nombres et les figures

```bash
pip install "civiqhub-selene[viz] @ git+https://github.com/civiqhub/civiqhub-selene@c29d11545113f0a25c12ccd2c196b14d720350e7"
python experiments/compute.py consultation
python experiments/compute.py assembly
python experiments/compute.py scaling
python experiments/compute.py arrival
python experiments/figures.py
```

`scaling` et `arrival` mesurent des temps : les lancer seuls, sans autre calcul sur la
machine. Leurs fichiers notent le processeur et le nombre de cœurs. Les valeurs du dépôt
viennent d'un Intel Xeon à 2,30 GHz, 2 cœurs.

## Règles

1. Aucun nombre saisi à la main : le poster lit `results/numbers.tex`, écrit par
   `experiments/figures.py` à partir des fichiers de `results/`.
2. Données synthétiques seulement. Aucune donnée de participant réel dans ce dépôt.
3. Les figures des illustrations sont dessinées par le moteur (`civiqhub_selene.viz`) ;
   le script ne change que la taille du texte, pour l'impression.
4. Notations : celles du poster PGM. Vocabulaire : membres et propositions ; une case
   est votée, montrée sans vote, ou non montrée.

## Points à valider

- Ligne sous les auteurs : « Adopt AI Hackathons 2026, Grand Palais, Paris », ajoutée
  sans consigne explicite. La mention « CiviqHub » en a été retirée (décision de Yanis,
  26/11/2026).
- Visuel Adopt AI : l'image fournie fait 582 × 357 px. Elle tient à la taille du
  bandeau mais reste douce à l'impression A0 ; un fichier officiel en haute définition
  ou vectoriel la remplacerait avantageusement (`figures/logos/`).
- Illustrations : elles reprennent les deux collectifs des exemples du moteur. Les
  papiers annoncés comme joints ne sont pas arrivés avec la demande ; leurs figures
  peuvent prendre la place de celles-ci, qui occupent des emplacements de taille fixe.
- Le poster ne montre que le co-clustering. Le sous-titre déplie l'acronyme complet,
  dont la lecture sémantique, absente du moteur à ce jour : la ligne « Limits » le dit.
