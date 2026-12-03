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
| Mesures | variance gris, Gini turquoise `#2A8A9B`, Leik graphite `#2F3542` ; Uncertain gris neutre |

Le violet est une nuance choisie ici (la marque n'en a pas) ; les trois teintes de verdict ne servent qu'aux verdicts.
Les constantes vivent dans `scripts/geom.py` et dans le bloc CSS de `scripts/build_poster.py`.

## Noms, logos et polices

- En-tête : acronyme **SELENE** (_Semantic and Entropic Likert Embeddings across a Network of Entities_, nom canonique du dépôt `selene-web`), participants (Baptiste Vallée, Valentin Potié, Alexandre Noël, Basile Plus, Yanis Gomes), logo Adopt AI en haut à droite.
- Logos des institutions (École polytechnique, HEC Paris, ENS Paris-Saclay, master MVA) en bas à droite, sur une plaque blanche pour rester lisibles en thème sombre. Fichiers recadrés dans `assets/logos/` ; le logo Adopt AI fait 250 × 250 px : prévoir un fichier plus grand pour l'impression.
- Polices : **Bricolage Grotesque** pour les titres et sous-titres (poster et titres des figures), **Inter** pour tout le reste. Fichiers `woff2` dans `fonts/` (licence OFL, textes inclus), chargés par `@font-face` : le poster ne dépend plus de Google Fonts. Les figures matplotlib utilisent deux TTF statiques de `fonts/ttf/`, produits par `scripts/make_display_fonts.py` (`fonttools` et `brotli`).

## Contenu

| Chemin | Rôle |
| --- | --- |
| `poster.html` | Poster (A0 paysage, 1189 × 841 mm, grille de 5945 × 4205 px), thème clair et sombre ; lit `fonts/`, `assets/logos/` et `figures/` |
| `poster.pdf` | Export A0, une page |
| `figures/p1_…` à `p6_…` | Les six figures du poster (PNG 200 dpi + SVG) |
| `figures/dossier/` | Figures du dossier mathématique (fig1 à fig9) |
| `docs/dossier-mathematique.md` | Formules, démonstrations, résultats vérifiés, choix de modélisation |
| `docs/resultats.txt` | Sorties numériques citées par le dossier (graine 20261203) |
| `docs/bibliographie.md`, `docs/references.bib` | 73 références, vérifiées en ligne sauf mention contraire (22 recommandées) |
| `fonts/`, `assets/logos/` | Polices (Bricolage Grotesque, Inter) et logos de l'en-tête et du bas de page |
| `scripts/` | Code qui produit tout ce qui précède |

Les neuf blocs du poster :

1. **Transport ordinal** : `W₁(p, q) = Σ |F_c(p) − F_c(q)|` et Leik comme distance à l'unanimité (`p1`).
2. **Leik ou Gini** : une recette, deux courbes φ (`p2`).
3. **Géométrie du biais** : hexbin de 600 000 histogrammes tirés uniformément, cloche (variance), cloche (Gini), triangle (Leik) (`p3`).
4. **A priori qualitatif de Leik** : quatre hypothèses et comparaison avec variance et Gini.
5. **Du triangle de Leik à l'écran** : hexbin sur les écrans, transformations A (camps) et B (Leik redressé) (`p4`).
6. **Règle de décision** : régions τ et δ, rail du consensus, un point Uncertain et son nuage a posteriori (SVG en ligne, `hero_svg.py`).
7. **Auto-configuration** de τ, δ, du minimum de votes et de la certitude, et sa limite d'instabilité (`p6`).
8. **Fréquentiste ou bayésien** : nuages a posteriori, certitude, erreur selon n (`p5`).
9. **Transparence** du calcul dans `civiqhub-selene` et perspectives (co-clustering, HDBSCAN).

## Reproduire

Python 3.11 ou plus, `numpy`, `scipy`, `matplotlib`. Graine de base : 20261203.

```bash
cd verdicts/scripts
python make_display_fonts.py    # une fois : TTF des titres des figures
python figures_poster.py        # figures p1 à p6  (ou : python figures_poster.py p3)
python build_poster.py          # écrit ../poster.html
python run_all.py               # dossier : docs/resultats.txt et figures/dossier/ (environ une minute)
```

Export PDF A0 (Playwright, Chromium) : ouvrir `poster.html` avec le média `print`, format 1189 × 841 mm,
fonds imprimés, marges nulles. La feuille de style d'impression met le poster à l'échelle.

## Étiquettes

Chaque énoncé du poster porte l'une des marques : **démontré**, **vérifié** (numériquement ou en ligne),
**choix de modélisation**, **hypothèse**, **proposé** (API qui n'existe pas encore dans `civiqhub-selene`).

## Limites connues

- Les formules sont écrites en Unicode et en HTML, pas en LaTeX.
- Les affiliations individuelles des participants ne sont pas indiquées ; seuls les logos des institutions figurent en bas à droite.
- `judge`, `leik`, `gini`, `camps` et `triangle_weights` sont des propositions d'API, pas du code livré.
- L'auto-configuration est instable (τ ∈ [0,32 ; 0,53] au rééchantillonnage) : ses sorties sont des suggestions.
