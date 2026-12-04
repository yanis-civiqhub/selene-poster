# Le triangle des verdicts : poster A0 et dossier mathématique

Poster scientifique de `civiqhub-selene` sur le « triangle des verdicts » : de l'histogramme de votes
(5 niveaux de Likert) au verdict To debate / To adopt / To reject / Indifferent, calcul par calcul.
Il est distinct du poster LaTeX « co-clustering » de la racine du dépôt (`poster.tex`).

**Statut : brouillon, proposition du 4 décembre 2026.** Le poster ne présente plus qu'un redressement
vertical, valable pour toutes les mesures ; la projection A et le traitement de l'incertitude ont été retirés
(contenu de la branche `poster-verdicts-exemples`, à confirmer). Données synthétiques uniquement, aucune
appartenance individuelle.

## Orientation et palette

Convention d'interface (décision du 3 décembre 2026) : **pyramide verticale**, To debate au sommet, To reject
en bas à gauche, To adopt en bas à droite ; l'axe Likert (rail du consensus, de 1 à 5) est la base, à l'horizontale.
Les régions portent les noms de l'interface (`selene-web`) : To debate, To reject, To adopt, et Indifferent au centre
(décision du 4 décembre 2026 ; constante `VERDICT` de `scripts/sections.py`, libellés de `scripts/hero_svg.py`).

| Rôle | Couleur |
| --- | --- |
| To debate | violet `#9B5DE5` (trait `#7F45CC`, texte `#6B3AB8`) |
| To reject | orange `#D97858`, le même que « Pas du tout d'accord » (Likert 1) |
| To adopt | bleu `#285786`, le même que « Tout à fait d'accord » (Likert 5) |
| Mesures | Leik graphite `#2F3542`, Gini turquoise `#2A8A9B`, Tastle–Wierman ocre `#C08A10`, van der Eijk olive `#6E8B3D` ; Indifferent gris neutre |

Le violet est une nuance choisie ici (la marque n'en a pas) ; les trois teintes de verdict ne servent qu'aux verdicts.
Les constantes vivent dans `scripts/geom.py` et dans le bloc CSS de `scripts/build_poster.py`.

## Noms, logos et polices

- En-tête : acronyme **SELENE** (_Semantic and Entropic Likert Embeddings across a Network of Entities_, nom canonique du dépôt `selene-web`), participants (Baptiste Vallée, Valentin Potié, Alexandre Noël, Basile Plus, Yanis Gomes), logo Adopt AI en haut à droite (version détourée `assets/logos/adopt-ai-on-dark.png`, issue de `figures/logos/` à la racine du dépôt).
- Logos des institutions (École polytechnique, HEC Paris, ENS Paris-Saclay, master MVA) en bas à droite, sur une plaque blanche pour rester lisibles en thème sombre. Fichiers recadrés dans `assets/logos/`.
- Polices : **Bricolage Grotesque** pour les titres et sous-titres (poster et titres des figures), **Inter** pour tout le reste, Latin Modern Math pour les formules. Fichiers `woff2` dans `fonts/` (licence OFL, textes inclus), chargés par `@font-face` : le poster ne dépend plus de Google Fonts. Les figures matplotlib utilisent deux TTF statiques de `fonts/ttf/`, produits par `scripts/make_display_fonts.py` (`fonttools` et `brotli`).

## Contenu

| Chemin | Rôle |
| --- | --- |
| `poster.html` | Poster (A0 paysage, 1189 × 841 mm, grille de 5945 × 4205 px), thème clair et sombre ; lit `fonts/`, `assets/logos/` et `figures/` |
| `poster.pdf` | Export A0, une page |
| `figures/p2_…`, `p3_…`, `p5_…`, `p7_…` | Les figures du poster (PNG 200 dpi + SVG) |
| `figures/dossier/` | Figures du dossier mathématique (fig1 à fig9) |
| `docs/dossier-mathematique.md` | Formules, démonstrations, résultats vérifiés, choix de modélisation |
| `docs/resultats.txt` | Sorties numériques citées par le dossier (graine 20261203) |
| `docs/bibliographie.md`, `docs/references.bib` | 73 références, vérifiées en ligne sauf mention contraire (22 recommandées) |
| `fonts/`, `assets/logos/` | Polices (Bricolage Grotesque, Inter, Latin Modern Math) et logos de l'en-tête et du bas de page |
| `scripts/` | Code qui produit tout ce qui précède |

Les huit blocs du poster :

1. **Le repère : position et dissensus** (deux colonnes) : `Φ_m : p ↦ (t(p), d_m(p))`, `t` = vote moyen ramené à [0, 1], `d_m` au choix ; Leik = coût du transport optimal (coût `c(i, j) = |i − j|`) vers le consensus le plus proche ; Gini, Tastle–Wierman et van der Eijk écrits dans le même langage.
2. **Quatre mesures de dissensus : à quoi sert chacune** (deux colonnes) : les quatre mesures sur six distributions (`p2`), ce que chacune mesure, la choisir pour / l'éviter si, Gini ≥ Leik (démontré).
3. **Quatre histogrammes, quatre mesures, quatre formes** : domaines (t, d), avec une unanimité au coin (`p3`).
4. **Redresser chaque domaine en triangle** : `d' = 2·min(t, 1 − t)·(d − ℓ_m)/(u_m − ℓ_m)`, purement graphique, pour toutes les mesures (`p5`).
5. **Le triangle des verdicts** : régions aux noms de l'interface, nuage gris de 60 propositions synthétiques, zoom sur la proposition n° 17 (SVG en ligne, `hero_svg.py`).
6. **Régler les seuils par des budgets** : `N_D = 12` débats, `N_A = 25` adoptions, au plus `α = 0,35` d'insatisfaits, d'où τ = 0,48 et δ = 0,20 (`p7`).
7. **L'algorithme**, de l'histogramme à la classe ; le placement et le redressement dépendent de la mesure choisie.
8. **Le MCP : l'interface de l'agent avec le collectif** (deux colonnes) : « le MCP est à l'agent ce que la datavisualisation est à l'humain ». Schéma en ligne (`mcp_svg.py`) : les votes agrégés de N humains, le moteur, puis deux interfaces, la datavisualisation pour un humain et le serveur MCP `selene-mcp` pour un agent ; un seul agent lit ainsi tout un collectif (one-to-many). Les cinq outils cités viennent de `services/mcp` du dépôt `civiqhub-selene` (version de développement 0.1.0.dev0, pas encore publiée).

Les formules sont en MathML (police Latin Modern Math, `fonts/latinmodern-math.otf`, licence GUST), écrites avec `scripts/mml.py` ;
les rangées sont construites par `scripts/sections.py`. Le poster ne traite plus l'incertitude (état Incertain, certitude, a posteriori).

## Reproduire

Python 3.11 ou plus, `numpy`, `scipy`, `matplotlib`. Graine de base : 20261203.

```bash
cd verdicts/scripts
python make_display_fonts.py    # une fois : TTF des titres des figures
python figures_poster.py        # figures p2, p3, p5, p7  (ou : python figures_poster.py p3)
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

- Les formules sont en MathML, pas en LaTeX ; le texte de la licence GUST de Latin Modern Math n'est pas encore joint à `fonts/`.
- Les affiliations individuelles des participants ne sont pas indiquées ; seuls les logos des institutions figurent en bas à droite.
- `judge`, `dissensus(c, mesure=…)`, `camps` et `triangle_weights` sont des propositions d'API, pas du code livré.
- Les seuils τ et δ découlent des budgets choisis (`N_D`, `N_A`, `α`) : ce sont des réglages, pas des constantes.
- Le dossier mathématique (`docs/`) et ses figures décrivent encore l'état précédent (transformations A et B, incertitude) ; ils ne sont pas réalignés sur le poster.
