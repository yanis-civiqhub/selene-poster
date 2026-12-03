# Le triangle des verdicts : poster A0 et dossier mathématique

Poster scientifique de `civiqhub-selene` sur le « triangle des verdicts » : de l'histogramme de votes
(5 niveaux de Likert) au verdict To debate / To adopt / To reject / Uncertain, calcul par calcul.
Il est distinct du poster LaTeX « co-clustering » de la racine du dépôt (`poster.tex`).

**Statut : brouillon, proposition du 3 décembre 2026.** Le choix de la transformation de bord (A ou B) n'est
pas tranché ; le poster présente les deux avec leurs formules exactes et une recommandation à valider.
Données synthétiques uniquement, aucune appartenance individuelle.

## Orientation et palette

Convention d'interface (décision du 3 décembre 2026) : **pyramide verticale**, To debate au sommet, To reject
en bas à gauche, To adopt en bas à droite ; l'axe Likert (rail du consensus, de 1 à 5) est la base, à l'horizontale.

| Rôle | Couleur |
| --- | --- |
| To debate | violet `#9B5DE5` (trait `#7F45CC`, texte `#6B3AB8`) |
| To reject | orange `#D97858`, le même que « Pas du tout d'accord » (Likert 1) |
| To adopt | bleu `#285786`, le même que « Tout à fait d'accord » (Likert 5) |
| Mesures | Leik graphite `#2F3542`, Gini turquoise `#2A8A9B`, Tastle–Wierman ocre `#C08A10`, van der Eijk olive `#6E8B3D` ; Uncertain gris neutre |

Le violet est une nuance choisie ici (la marque n'en a pas) ; les trois teintes de verdict ne servent qu'aux verdicts.
Les constantes vivent dans `scripts/geom.py` et dans le bloc CSS de `scripts/build_poster.py`.

## Contenu

| Chemin | Rôle |
| --- | --- |
| `poster.html` | Poster autonome (A0 paysage, 1189 × 841 mm, grille de 5945 × 4205 px), thème clair et sombre |
| `poster.pdf` | Export A0, une page |
| `figures/p1_…` à `p6_…` | Les six figures du poster (PNG 200 dpi + SVG) |
| `figures/dossier/` | Figures du dossier mathématique (fig1 à fig9) |
| `docs/dossier-mathematique.md` | Formules, démonstrations, résultats vérifiés, choix de modélisation |
| `docs/resultats.txt` | Sorties numériques citées par le dossier (graine 20261203) |
| `docs/bibliographie.md`, `docs/references.bib` | 73 références, vérifiées en ligne sauf mention contraire (22 recommandées) |
| `scripts/` | Code qui produit tout ce qui précède |

Les neuf blocs du poster :

1. **Le repère : position et dissensus** : `t = W₁(p, tous à 1)/4 = (moyenne − 1)/4` (la moyenne est la distance au rejet unanime, démontré), `d = ½ min_j W₁(p, tous à j)` (Leik par défaut, consensus le moins cher = médiane) et `d ≤ 2·min(t, 1 − t)` (`p1`).
2. **Quatre mesures de dissensus, en option** : Leik (défaut), Gini, Tastle–Wierman, van der Eijk sur six distributions, et ce que chacune mesure, ce à quoi elle réagit, ce qu'elle cache (`p2`).
3. **Quatre histogrammes, quatre mesures, quatre formes** : le domaine (t, d) de chaque mesure (Leik triangle à encoches de ¼, Gini cloche 4t(1−t), Tastle–Wierman cloche d'entropie H(t), van der Eijk triangle à encoches de ⅛) avec les quatre histogrammes de référence ; bornes démontrées en trait plein, vérifiées sur la grille au pas de 1/40 en pointillé (`p3`).
4. **Quelle mesure pour quoi** : raisons de choisir chaque mesure, ce qui les sépare (Gini ≥ Leik démontré), un τ par mesure.
5. **Du triangle de Leik à l'écran** : les mêmes quatre histogrammes sur Leik brut, A (camps) et B (Leik redressé) (`p4`).
6. **Règle de décision** : régions τ et δ, rail du consensus, un point Uncertain et son nuage a posteriori (SVG en ligne, `hero_svg.py`).
7. **Auto-configuration** de τ, δ, du minimum de votes et de la certitude, et sa limite d'instabilité (`p6`).
8. **Fréquentiste ou bayésien** : nuages a posteriori, certitude, erreur selon n (`p5`).
9. **Transparence** du calcul dans `civiqhub-selene` et perspectives (co-clustering, HDBSCAN).

## Reproduire

Python 3.11 ou plus, `numpy`, `scipy`, `matplotlib`. Graine de base : 20261203.

```bash
cd verdicts/scripts
python figures_poster.py        # figures p1 à p6  (ou : python figures_poster.py p3)
python build_poster.py          # écrit ../poster.html
python run_all.py               # dossier : docs/resultats.txt et figures/dossier/ (environ une minute)
```

Export PDF A0 (Playwright, Chromium) : ouvrir `poster.html` avec le média `print`, format 1189 × 841 mm,
fonds imprimés, marges nulles. La feuille de style d'impression met le poster à l'échelle.

## Exemples plutôt que tirage uniforme

Les blocs 3 à 5 ne montrent plus de densités ni de pourcentages calculés sur un tirage uniforme des histogrammes
(Dirichlet(1)). Ce tirage n'est pas une référence neutre : il ne produit presque jamais de consensus
(P(un niveau ≥ 80 %) = 0,8 %), alors qu'une vraie consultation en compte beaucoup. Les quatre histogrammes de
référence sont définis dans `EXAMPLES` (`scripts/figures_poster.py`).

Le dissensus est une option : Leik par défaut (blocs 1, 3, 5), Gini, Tastle–Wierman (`geom.tw_d`) et van der Eijk
(`geom.vde_d`, vérifié sur l'exemple de l'article : A = 0,61) comparés aux blocs 2 et 4. La variance n'est plus présentée.

## Étiquettes

Chaque énoncé du poster porte l'une des marques : **démontré**, **vérifié** (numériquement ou en ligne),
**choix de modélisation**, **hypothèse**, **proposé** (API qui n'existe pas encore dans `civiqhub-selene`).

## Limites connues

- Les formules sont écrites en Unicode et en HTML, pas en LaTeX.
- La bannière ne liste pas encore les auteurs.
- `judge`, `dissensus(c, mesure=…)`, `camps` et `triangle_weights` sont des propositions d'API, pas du code livré.
- L'auto-configuration est instable (τ ∈ [0,32 ; 0,53] au rééchantillonnage) : ses sorties sont des suggestions.
