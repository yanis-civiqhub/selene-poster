# Le triangle des verdicts : poster A0 et dossier mathématique

Poster scientifique de `civiqhub-selene` sur le « triangle des verdicts » : de l'histogramme de votes
(5 niveaux de Likert) au verdict To debate / To adopt / To reject / Uncertain, calcul par calcul.
Il est distinct du poster LaTeX « co-clustering » de la racine du dépôt (`poster.tex`).

**Statut : brouillon, proposition du 4 décembre 2026.** Le poster ne présente plus qu'un redressement
vertical, valable pour toutes les mesures ; la projection A et le traitement de l'incertitude statistique ont été retirés
(contenu de la branche `poster-verdicts-exemples`, à confirmer). Données synthétiques uniquement, aucune
appartenance individuelle.

## Orientation, règle des trois disques et palette

Convention d'interface (décision du 3 décembre 2026) : **pyramide verticale**, To debate au sommet, To reject
en bas à gauche, To adopt en bas à droite ; l'axe Likert (rail du consensus, de 1 à 5) est la base, à l'horizontale.

**Règle des trois disques** (celle de l'interface `selene-web`, `features/verdicts/lib/classify-verdict.ts`) : chaque pôle
porte un disque centré sur son sommet, dans le triangle de côté 1. Deux degrés de liberté seulement : `r_D` pour
To debate, et un seul rayon `r_C` pour To adopt et To reject (symétrie). Un point prend le verdict du disque qui
le contient ; s'il y en a deux, celui de plus petite puissance `ρ_k² − r_k²` (la frontière est la corde commune) ;
hors des trois disques, il est **Uncertain**. Les régions portent les noms de l'interface (constante `VERDICT` de
`scripts/sections.py`, libellés de `scripts/hero_svg.py`) ; « Uncertain » remplace « Indifferent » (4 décembre 2026).
La règle vit dans `scripts/geom.py` (`pole_dist`, `disc_power`, `classify_discs`).

**Direction artistique** (4 décembre 2026, thème carbone) : le poster est en carbone et blanc, sans bleu ni jaune
dans le thème. Toutes les couleurs viennent de la palette de marque (`design-system/tokens/source/brand.json` de
`selene-web`) ; la couleur est réservée aux votes (Likert) et aux verdicts.

| Rôle | Couleur |
| --- | --- |
| Chrome (en-tête, barres de titre, pied de page à fond perdu) | carbone `#1F1F1E` (neutral-carbon), texte et pastilles numérotées en blanc |
| Papier, cartes, encadrés | gris clair `#E5E5E5`, blanc, `#F5F5F5` ; texte `#141414`, texte secondaire `#666666` |
| To debate | violet `#8B4BD3` (accent-violet-500 de l'interface ; trait `#7637BD`, texte `#622C9E`) |
| To reject | orange `#D97858`, le même que « Pas du tout d'accord » (Likert 1) ; texte `#861D14` |
| To adopt | bleu `#285786`, le même que « Tout à fait d'accord » (Likert 5) |
| Uncertain | gris `#E3DEDE` (Likert 3), texte `#666666` |
| Mesures | quatre tons de carbone, du plus sombre au plus clair : Leik `#1F1F1E`, Gini `#666666`, Tastle–Wierman `#A6A6A6`, van der Eijk `#D9D9D9` |

Les trois teintes de verdict ne servent qu'aux verdicts. Les quatre tons de mesure (blocs 2, 3 et 4) sont toujours
cernés de carbone et accompagnés du nom de la mesure, avec une pastille carrée du même ton à côté du nom ; l'écart
de clarté entre tons voisins est de 16 au moins (ΔE OKLab × 100 : 27,1 ; 21,5 ; 16,0), et un ton gris ne dépend pas
de la vision des couleurs. Les domaines et les nuages des blocs 3 et 4 sont tracés en carbone. Les constantes vivent
dans `scripts/geom.py` (`CARBON`, `LEIK_C`, `GINI_C`, `TW_C`, `VDE_C`, `MEAS_EDGE`) et dans le bloc CSS de
`scripts/build_poster.py`.

## Noms, logos et polices

- En-tête : acronyme **SELENE** (_Semantic and Entropic Likert Embeddings across a Network of Entities_, nom canonique du dépôt `selene-web`), participants (Baptiste Vallée, Valentin Potié, Alexandre Noël, Basile Plus, Yanis Gomes), logo Adopt AI en haut à droite (version détourée `assets/logos/adopt-ai-on-dark.png`, issue de `figures/logos/` à la racine du dépôt).
- Logos des institutions (École polytechnique, HEC Paris, ENS Paris-Saclay, master MVA) en bas à droite, posés directement sur le pied carbone, sans plaque ni filet, tous à la même hauteur : celle de l'espace intérieur du pied. `scripts/trim_logos.py` recadre chaque fichier de `assets/logos/` sur son encre, rend le fond transparent et écrit une version blanche `*-white.png`, celle que le pied utilise.
- Polices : **Bricolage Grotesque** pour les titres et sous-titres (poster et titres des figures), **Inter** pour tout le reste, Latin Modern Math pour les formules. Fichiers `woff2` dans `fonts/` (licence OFL, textes inclus), chargés par `@font-face` : le poster ne dépend plus de Google Fonts. Les figures matplotlib utilisent deux TTF statiques de `fonts/ttf/`, produits par `scripts/make_display_fonts.py` (`fonttools` et `brotli`).

## Pied de page : open source

Le pied carbone porte, de gauche à droite : les quatre messages clés, le bloc open source, les références et les logos.
Le bloc open source met en avant quatre faits, vérifiés le 4 décembre 2026 :

| Élément du pied | Fait vérifié |
| --- | --- |
| Open source, `github.com/civiqhub/civiqhub-selene` | dépôt public |
| Licence Apache 2.0 | licence du dépôt et du paquet |
| `pip install civiqhub-selene` | paquet publié sur PyPI, dernière version 0.3.0 (Python 3.11 ou plus) |
| `docker run -p 127.0.0.1:8765:8765 ghcr.io/civiqhub/selene-mcp` | image publique du serveur MCP, publiée depuis `main` le 4 décembre 2026 ; elle démarre le transport HTTP sur le port 8765 avec l'exemple synthétique embarqué |

La commande Docker du poster est volontairement courte : elle n'ouvre le port que sur la machine locale. `docs/mcp.md` de
`civiqhub-selene` recommande, pour tout autre usage, d'épingler un condensat vérifié plutôt que l'étiquette `latest`
et de fixer `SELENE_MCP_TOKEN`.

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
3. **Quatre histogrammes, quatre mesures, quatre domaines** : en haut, quatre histogrammes témoins dans leur carte, chacun avec sa forme (● unanimité, ■ consensus tiède, ▲ deux camps, ◆ uniforme) ; en bas, les mêmes formes dans le domaine (t, d) de chaque mesure (`p3`). Les formes sont reprises au bloc 4.
4. **Redresser chaque domaine en triangle** : `d' = 2·min(t, 1 − t)·(d − ℓ_m)/(u_m − ℓ_m)`, purement graphique, pour toutes les mesures (`p5`).
5. **Le triangle des verdicts** : trois disques et leurs arcs, les deux rayons cotés (`r_D = 0,48`, `r_C = 0,51`), la corde entre deux disques qui se coupent, la zone Uncertain, nuage gris de 60 propositions synthétiques, zoom sur la proposition n° 17 (SVG en ligne, `hero_svg.py`) ; en dessous, la règle `classe(p)` par la puissance `π_k = ρ_k² − r_k²`.
6. **Régler les deux rayons par des budgets** (proposition) : `N_D = 12` débats fixent `r_D`, la `N_D`-ième plus petite distance au pôle To debate ; `N_A = 25` adoptions fixent `r_C`, la `N_A`-ième plus petite distance au pôle To adopt hors du disque de débat ; `α = 0,35` (part maximale d'opposants) est un garde-fou qui plafonne `r_C`. Sur les 60 propositions : `r_D = 0,48`, `r_C = 0,51`, soit 12 To debate, 25 To adopt, 12 To reject, 11 Uncertain (`p7`, fonction `radii` de `figures_poster.py`).
7. **L'algorithme**, de l'histogramme à la classe, en sept étapes ; le placement et le redressement dépendent de la mesure choisie, puis viennent les distances aux trois pôles, les rayons et la classe.
8. **Le MCP : l'interface de l'agent avec le collectif** (deux colonnes) : « le MCP est à l'agent ce que la datavisualisation est à l'humain ». Schéma en ligne (`mcp_svg.py`) : les votes agrégés de N humains, le moteur, puis deux interfaces, la datavisualisation pour un humain et le serveur MCP `selene-mcp` pour un agent ; un seul agent lit ainsi tout un collectif (one-to-many). Les sept outils cités (`describe_pipeline`, `list_datasets`, `get_verdicts`, `get_item`, `place_histograms`, `sweep_setting`, `compare_settings`) et les réglages `debate_threshold` et `neutral_band` viennent de `services/mcp` du dépôt `civiqhub-selene` (`docs/mcp.md` au 4 décembre 2026, version de développement 0.1.0.dev0 ; image publique `ghcr.io/civiqhub/selene-mcp` depuis le 4 décembre 2026).

Les formules sont en MathML (police Latin Modern Math, `fonts/latinmodern-math.otf`, licence GUST), écrites avec `scripts/mml.py` ;
les rangées sont construites par `scripts/sections.py`. Le poster ne traite pas l'incertitude statistique (certitude, a posteriori) : « Uncertain » y désigne seulement la zone hors des trois disques.

## Reproduire

Python 3.11 ou plus, `numpy`, `scipy`, `matplotlib`. Graine de base : 20261203.

```bash
cd verdicts/scripts
python make_display_fonts.py    # une fois : TTF des titres des figures
python trim_logos.py            # une fois (Pillow) : logos recadrés, fond transparent, versions blanches
python figures_poster.py        # figures p2, p3, p5, p7  (ou : python figures_poster.py p3)
python build_poster.py          # écrit ../poster.html
python run_all.py               # dossier : docs/resultats.txt et figures/dossier/ (environ une minute)
```

Export PDF A0 (Playwright, Chromium) : ouvrir `poster.html` avec le média `print`, format 1189 × 841 mm,
fonds imprimés, marges nulles. La feuille de style d'impression met le poster à l'échelle.

## Exemples plutôt que tirage uniforme

Les blocs 3 et 4 ne montrent plus de densités ni de pourcentages calculés sur un tirage uniforme des histogrammes
(Dirichlet(1)). Ce tirage n'est pas une référence neutre : il ne produit presque jamais de consensus
(P(un niveau ≥ 80 %) = 0,8 %), alors qu'une vraie consultation en compte beaucoup. Les quatre histogrammes de
référence sont définis dans `EXAMPLES` (`scripts/figures_poster.py`).

Le dissensus est une option : Leik par défaut (blocs 1, 3, 5, 6), Gini, Tastle–Wierman (`geom.tw_d`) et van der Eijk
(`geom.vde_d`, vérifié sur l'exemple de l'article : A = 0,61) comparés aux blocs 2 et 4. La variance n'est plus présentée.

## Étiquettes

Chaque énoncé du poster porte l'une des marques : **démontré**, **vérifié** (numériquement ou en ligne),
**choix de modélisation**, **hypothèse**, **proposé** (API qui n'existe pas encore dans `civiqhub-selene`).

## Limites connues

- Les formules sont en MathML, pas en LaTeX ; le texte de la licence GUST de Latin Modern Math n'est pas encore joint à `fonts/`.
- Les affiliations individuelles des participants ne sont pas indiquées ; seuls les logos des institutions figurent en bas à droite.
- `judge`, `dissensus(c, mesure=…)`, `camps` et `triangle_weights` sont des propositions d'API, pas du code livré.
- Les rayons `r_D` et `r_C` découlent des budgets choisis (`N_D`, `N_A`, `α`) : ce sont des réglages, pas des constantes. Le passage des budgets aux rayons est une proposition ; l'interface, elle, règle les deux rayons à la main (0,40 et 0,15 par défaut).
- Avec `r_C = 0,51 > ½`, les disques To adopt et To reject se coupent près du milieu de la base : la corde `t = ½` les départage.
- Le moteur Python et le serveur MCP de `civiqhub-selene` appliquent encore des seuils droits (poids de débat ≥ `debate_threshold`, bande neutre sur la polarité) : la règle des trois disques n'existe aujourd'hui que dans l'interface et sur ce poster.
- La palette de marque fournie n'a pas de violet : To debate reprend le violet de l'interface (`accent-violet`).
- `pip install civiqhub-selene` installe aujourd'hui la version 0.3.0, qui ne contient pas encore le triangle des verdicts (module `civiqhub_selene.ordinal`, présent seulement dans la version de développement 0.4.0.dev0). La commande du pied ne donnera le triangle qu'après la publication de la 0.4.0.
- Les logos des institutions sont affichés en blanc sur le pied carbone (silhouettes produites par `trim_logos.py`) : un choix du poster, à valider au regard des chartes de chaque institution.
- Les quatre tons de mesure sont un choix du poster ; le bleu, le sarcelle, l'olive et le framboise de la version précédente ont été retirés.
- Le dossier mathématique (`docs/`) et ses figures décrivent encore l'état précédent (transformations A et B, incertitude, seuils droits τ et δ, ancienne palette) ; ils ne sont pas réalignés sur le poster.
