# Triangle des verdicts de SELENE : dossier mathématique

*3 décembre 2026. Fond mathématique et algorithmique du poster. Données synthétiques uniquement, aucune appartenance individuelle. Rien n'a été modifié dans un dépôt, une PR, Notion ou Supabase.*

**Étiquettes.** Chaque énoncé porte l'une des marques suivantes :

- **[Fait démontré]** : preuve ou esquisse donnée ici ;
- **[Vérifié numériquement]** : script, graine et ligne de `resultats.txt` (section `Vx.y`) ;
- **[Choix de modélisation]** : justification et alternatives données ;
- **[Hypothèse/ouvert]** : non établi, ou dépendant du générateur synthétique.

Ce dossier prolonge `regimes-collectifs/formalisation/rapport.md` (cité « rapport ») sans le refaire.

**Reproduire.** `python scripts/run_all.py`, lancé depuis n'importe quel répertoire de travail (numpy 2.5, scipy 1.18, matplotlib 3.11), réécrit `docs/resultats.txt` et les figures du dossier (PNG 200 dpi + SVG) dans `figures/dossier/`. Les figures du poster (`p1` à `p6`) viennent de `scripts/figures_poster.py` (voir `README.md`).

- Graine de base : 20261203.
- Scripts : `scripts/geom.py` (objets et transformations), `v1_transformations.py` (§ a–c), `v2_statistique.py` (§ d), `v3_decision_autoconfig.py` (§ e–f), `figures_geometrie.py`.
- `geom.B_w` est une réécriture vectorisée de `triangle-interactions/straighten.py`. Elle coïncide avec l'original à 3·10⁻¹⁶ près (V1.0).
- Deux relances successives donnent des sorties identiques.

---

## Résumé

1. **A (camps) est une bijection exacte, mais d'un quotient.** A se factorise en Δ⁴ → Δ² (contre, neutre, pour) suivi d'un homéomorphisme affine par morceaux Δ² → triangle, de bord à bord.
   - Il couvre 100 % du triangle, sans encoche, sans atome et sans masse sur les côtés.
   - Il perd **toute** l'intensité : la fibre a 2 dimensions, et 4 et 5 tombent au même point.
   - Il écrase aussi le rail Likert : sur le rail, A ne garde que 3 positions de consensus (0, ½, 1), contre 5 pour Leik.
2. **B (Leik redressé) est une bijection de la zone atteignable de Leik sur le triangle.** Il couvre 100 % du triangle et garde l'intensité, sauf sur les « moustaches ».
   - Ces moustaches ne sont pas négligeables en probabilité : 0,52 % de la masse uniforme tombe **exactement** sur les sommets Reject ou Adopt.
   - 12,5 % de la masse reste collée aux côtés supérieurs.
   - Exemple : 87,5 % « pas du tout » + 12,5 % « tout à fait » s'affiche comme une unanimité.
3. **Les deux transformations sont monotones pour la polarité** e = w_adopt − w_reject (dominance stochastique d'ordre 1). Aucune ne l'est composante par composante.
   - Leik brut l'était ; B perd cette propriété.
4. **Statistique.** Sur le générateur synthétique, A se trompe moins que B à tout n : 19 % contre 23 % à n = 15 sans état Incertain, 6,7 % contre 6,1 % avec.
   - A laisse aussi moins d'incertains (44 % contre 50 % à n = 15).
   - Le prior de Jeffreys est le mieux calibré (ECE 0,017–0,026 à n = 15).
   - Le bootstrap est sur-confiant à petit n.
5. **Recommandation** (pas une décision) : **A pour la position et le verdict**, l'intensité encodée à part, et Leik et Gini dans la fiche. Cadre **bayésien Dirichlet(½)**, certitude a posteriori, règle de rejet de Chow à 0,8.
6. **L'auto-configuration n'est pas stable.**
   - τ = 0,41 ne gagne que d'un cheveu sur 0,53 (largeurs de trou 0,048 contre 0,045).
   - Quand chaque point est remplacé par un de ses rééchantillons, τ varie de 0,32 à 0,53, et minN vaut 150 dans 27 cas sur 48.
   - Le « flou » est comparé à δ dans deux unités différentes, à un facteur 2 près.

---

## a. Objets et mesures (K = 5)

### a.1 Objets

- **Histogramme** : comptes c = (c₁…c₅) et n = Σcₖ. Le moteur `civiqhub-selene` porte déjà ces comptes dans `VoteCounts` (scores −2..+2, `shares`, `cumulative_shares` en `Fraction`, `fingerprint()` ; `src/civiqhub_selene/ordinal/counts.py`).
- **Loi** : p = c/n ∈ Δ⁴ = {p ≥ 0, Σp = 1}.
- **Cumulées** : F_c = p₁+…+p_c pour c = 1..4. L'application p ↦ F est une bijection linéaire de Δ⁴ sur le **simplexe ordonné** 𝒞 = {0 ≤ F₁ ≤ F₂ ≤ F₃ ≤ F₄ ≤ 1}. [Fait démontré, rapport prop. 1]
- Les 5 sommets de 𝒞 sont les unanimités.
- La dominance stochastique d'ordre 1 (« p domine q ») s'écrit F^p ≤ F^q coordonnée par coordonnée.
- La moyenne normalisée vaut t = Σ(k−1)p_k/4 = 1 − (F₁+…+F₄)/4.
- Le transport ordinal vaut W₁(p,q) = Σ|F^p_c − F^q_c|.
- **Camps** : g = p₁+p₂ = F₂ (contre), n₀ = p₃ (neutre), f = p₄+p₅ = 1−F₃ (pour).

### a.2 Mesures de dispersion

Définitions exactes à K = 5, valeurs aux points remarquables : V1.1.

| mesure | définition (K = 5) | ce qu'elle mesure | retenue pour le poster ? |
|---|---|---|---|
| **Leik** | d_L = ½ Σ_c min(F_c, 1−F_c) | distance de transport (en crans) à l'unanimité la plus proche, normalisée : d_L = (2/4)·W₁(p, unanimités) = ½·E\|X − méd X\| [Fait démontré, rapport prop. 4] | **oui**, base de B ; à afficher dans la fiche (« combien de crans pour mettre tout le monde d'accord ») |
| **Gini ordinal** (écart moyen normalisé = 1 − ℓ² de Blair–Lacy = IOV de Berry–Mielke = Leti) | d_G = Σ_c F_c(1−F_c) = E\|X−Y\|/2 | probabilité que deux votants tirés au hasard soient de part et d'autre d'un seuil, moyennée sur les seuils | **fiche seulement**. Comme position, biais vers Débattre : P(d_G > ½) = 0,861 sous la loi uniforme, contre 0,500 pour Leik (V1.2) [Vérifié numériquement] |
| **IQV** (Gini–Simpson normalisé) | (1 − Σp_k²)·5/4 | diversité **nominale** | **non**. Elle ignore l'ordre : IQV(bipolaire 2/4) = IQV(moitié 4/5) = 0,625 (V1.1), et P(> ½) = 0,983. Le mot « Gini » recouvre ici deux objets différents, à ne pas confondre sur le poster |
| **Variance normalisée** | v = Var(X)/4 (codes 1..5) | dispersion cardinale ; récompense les écarts lointains | non (dépend d'un codage par intervalles égaux) ; encoches 1/(K−1)² = 6,25 % [rapport, cor. 2] |
| **Tastle–Wierman** (dissension) | 1 − Cns, avec Cns = 1 + Σ p_k log₂(1 − \|k − μ\|/4) | dissension cardinale en logarithme | non (codage cardinal, pas de forme fermée de l'image) |
| **van der Eijk** | A par couches, 1 − A sur [0,1] après (1 − A)/2 | **forme** de l'histogramme : unimodal / uniforme / bipolaire | **descripteur secondaire**, pour distinguer « deux camps » et « dispersé » en zone Débattre (rapport § 7.6) |
| **Esteban–Ray** α = 1,6 | Σ_i Σ_j p_i^{1+α} p_j \|i−j\|, normalisé par la bipolaire 1/5 | polarisation (identification × aliénation) | non : non concave, écrase tout vers le bas (uniforme 0,185) |
| **Débat de A** | 2·min(f, g) | double du camp minoritaire = part maximale de votants appariables en paires « pour / contre » | **oui**, si A est retenu |

**Théorème d'image (rappel).** [Fait démontré, rapport th. 1 ; Vérifié numériquement V1.2] L'image de Δ⁴ par (t, d_L) est exactement la région {¼·2·min({4(1−t)}, 1−{4(1−t)}) ≤ d ≤ 2·min(t, 1−t)}, où {·} est la partie fractionnaire.

- On obtient le triangle moins **4 encoches = 1/(K−1) = 25 % de l'aire**. Le Monte-Carlo donne 0,2505.
- La borne basse est atteinte par les lois à deux niveaux voisins, la borne haute par les lois de médiane extrême, soit 12,45 % de la masse uniforme (V1.2), dont la fibre est de dimension 3.
- Les deux segments [R, (⅛, ¼)] et [(⅞, ¼), A] du bord sont dégénérés : bord haut et bord bas y coïncident. Ce sont les **moustaches**.
- Figure `fig1_leik_encoches`.

**Biais de Gini vers Débattre.** [Fait démontré, rapport prop. 7] Sous Dirichlet(1), (F₁..F₄) suit la loi des statistiques d'ordre de 4 uniformes. On en déduit E d_G = 2/3 et P(d_G > ½) = 0,861 (V1.2), avant toute donnée.

---

## b. Les deux transformations

Notations : w = (w_R, w_D, w_A) (reject, debate, adopt), de somme 1, et e = w_A − w_R. Coordonnées de travail : t' = (1+e)/2 et d' = w_D, qui forment une bijection affine avec w.

Repère écran du poster : Debate (0, √3/2) en haut à gauche, Adopt (1, √3/2) en haut à droite, Reject (½, 0) en bas. Le bord droit Reject–Adopt est le **rail des consensus** (d' = 0).

### b.1 Transformation A : camps

**Formules.** On pose m = min(f, g). Alors w_A(p) = (g − m + n₀/2, 2m, f − m + n₀/2). Elle se factorise en A = α ∘ π :

- **π(p) = (g, n₀, f)**, linéaire et surjective Δ⁴ → Δ² ;
- **α** est affine sur chacune des deux cellules :
  - C₊ = {f ≥ g} : α(g, n₀, f) = (n₀/2, 2g, f − g + n₀/2) ;
  - C₋ = {f ≤ g} : α(g, n₀, f) = (g − f + n₀/2, 2f, n₀/2).

**Inverse explicite** (`geom.A_inverse`).

- Si e ≥ 0 : (g, n₀, f) = (w_D/2, 2w_R, w_D/2 + e).
- Si e < 0 : (w_D/2 − e, 2w_A, w_D/2).

**Proposition A1 (bijection du quotient, couverture).** [Fait démontré ; Vérifié numériquement V1.4] α est un homéomorphisme affine par morceaux de Δ² sur le triangle T. A est donc une bijection de Δ⁴/∼ sur T, où p ∼ q ⇔ π(p) = π(q).

- **Bijection.** Sur C₊, α envoie les sommets (pour pur, tout neutre, bipolaire f = g = ½) sur (Adopt, milieu du rail, Debate). C'est l'unique application affine qui envoie le triangle C₊ sur le demi-triangle T₊ = {w_A ≥ w_R}, et elle est bijective. De même, C₋ va sur T₋.
- **Recollement.** Sur f = g, les deux formules valent (n₀/2, 2f, n₀/2) : α est continue.
- **Couverture.** T₊ ∪ T₋ = T, donc la couverture est totale.
- Numériquement, A(A⁻¹(w)) = w à 1,1·10⁻¹⁶ près sur 80 401 points du triangle, et A⁻¹(A(x)) = x à 1,1·10⁻¹⁶ près sur 200 000 points de Δ². La couverture empirique vaut 1,000, contre 0,782 pour Leik brut (grille 60 × 60, V1.4).
- **Sur Δ⁴, A n'est jamais injective.** Les fibres de π sont les produits {p₁+p₂ = g} × {p₄+p₅ = f}, de dimension [g > 0] + [f > 0] ≤ 2 : c'est exactement l'intensité dans chaque camp.

**Proposition A2 (pas d'encoche, pas d'atome, pas de masse au bord).** [Fait démontré ; V1.8] Le bord de T a pour préimage le bord de Δ², c'est-à-dire un camp vide ou n₀ = 0. C'est une face de Δ⁴, de mesure nulle sous toute loi à densité. Sous Dirichlet(1), P(sur un côté) = 0 et P(sur un sommet) = 0.

**Contradiction avec un travail précédent, à lire avec attention.** Le rapport worker (§ 3) annonce pour « (a) camps » une couverture de 0,883, avec des trous le long des côtés supérieurs. Il parle de **`regime_camps`**, la variante w = ((1−D)(1−t), D, (1−D)t) avec D = 4fg, et non de la proposition A de `gen2.py` étudiée ici. Sur notre protocole, `regime_camps` couvre 0,896, et **A couvre 1,000** (V1.4). Deux variantes « camps » circulent ; le poster doit nommer la bonne.

**Proposition A3 (monotonie).** [Fait démontré ; V1.6]

- e = f − g = (1 − F₃) − F₂ est une fonction décroissante de F, donc **croissante pour la dominance stochastique d'ordre 1**.
- Elle est **strictement** croissante seulement si F₂ ou F₃ change. Les déplacements 1→2 et 4→5 ne changent rien : le point reste fixe (P(e inchangé) = 1 pour ces pas, V1.6).
- **Les composantes ne sont pas monotones.** Si f < g, faire passer un neutre à « pour » baisse w_A = n₀/2, au profit du débat. C'est le cas de 47 % des pas 3→4 sous Dirichlet(1), et symétriquement de 52 % des pas 2→3 pour w_R.

**Proposition A4 (points remarquables).** [Fait démontré par calcul direct ; V1.5, figure `fig2_points_remarquables_A_B`]

| loi | A : (w_R, w_D, w_A) | lecture |
|---|---|---|
| unanimités 1 et 2 ; moitié 1/2 | (1, 0, 0) | même point (sommet Reject) |
| unanimités 4 et 5 ; moitié 4/5 | (0, 0, 1) | même point (sommet Adopt) |
| tout neutre (U3) | (½, 0, ½) | milieu du rail ; **seule** préimage dans Δ² |
| moitié 2/3 ; moitié 3/4 | (¾, 0, ¼) ; (¼, 0, ¾) | sur le rail |
| bipolaires 1/5 et 2/4 | (0, 1, 0) | même point (sommet Debate) |
| uniforme | (0,1 ; 0,8 ; 0,1) | |
| 87,5 % « 1 » + 12,5 % « 5 » | (0,75 ; 0,25 ; 0) | le débat reste visible |

**Proposition A5 (perte d'intensité).** [Fait démontré ; V1.7] Aucun déplacement intra-camp ne bouge le point : pousser toute l'intensité vers ±2 (2→1, 4→5) donne un déplacement de 0,000 (médiane et maximum). Pour B, c'est 0,156 en médiane.

- Sur le rail, A n'a que 3 positions de consensus : contre (0), neutre (½), pour (1), plus des mélanges.
- La position d'un point sur le rail vaut f + n₀/2, la moyenne de la variable à 3 camps.
- **Le rail Likert à 5 couleurs validé par Yanis (handoff, 3 déc. 00:25 et 00:49) perd donc ses repères ¼ et ¾ sous A.** C'est le coût UX principal de A.

**Proposition A6 (indifférence).** [Fait démontré ; V3.1]

- « Tout neutre » a une image unique, le milieu du rail.
- Le verdict Indifferent s'écrit 2m < τ et |f − g| < δ. Il implique f + g < τ + δ, donc **n₀ > 1 − τ − δ** (45 % aux défauts). On observe min n₀ = 0,452 parmi les indifférents.
- L'indifférence se lit directement comme « beaucoup de neutres, camps équilibrés ».

**Proposition A7 (densité induite).** [Fait démontré ; Vérifié numériquement V1.9, figure `fig4_densites_induites`]

- Si p ~ Dirichlet(1,…,1), alors (g, n₀, f) ~ Dirichlet(2, 1, 2) (agrégation).
- Sur C₊, (g, f) ↦ (w_D, e) = (2g, f − g) a pour jacobien 2.
- On en déduit une densité relative à l'uniforme sur T : **ρ_A(w) = 3 w_D (w_D + 2|e|)**.
  - Elle est nulle sur le rail, maximale (3) au sommet Debate.
  - Sa marginale w_D suit **Beta(2,2)**, et P(w_D ≥ τ) = 1 − 3τ² + 2τ³ = 0,648 à τ = 0,4.
- Vérification : KS contre Beta(2,2) = 0,0018 ; corrélation entre densité empirique et formule 0,9999.

**Proposition A8 (sensibilité).** [Fait démontré pour la borne ; Vérifié numériquement V1.10]

- |Δg| + |Δn₀| + |Δf| ≤ 2(|ΔF₂| + |ΔF₃|) ≤ 2·W₁, et α est affine par morceaux : A est lipschitzienne.
- Rapport empirique ‖Δécran‖ / W₁ : médiane 0,52, maximum 1,74.
- Bruit multinomial : écart-type de la position ≈ **0,69/√n** (côté du triangle = 1), contre 0,40/√n pour Leik brut et 0,50–0,59/√n pour B. **Les halos de A sont les plus larges** (`fig8_halos_n40`).

### b.2 Transformation B : Leik redressé

**Formules.** B = σ ∘ Λ, avec Λ(p) = (t, d_L) et σ affine par morceaux sur un éventail de 6 triangles (D, S_i, S_{i+1}) → (D, T_i, T_{i+1}), où :

- D = (½, 1) (sommet Debate en coordonnées (t, d)) ;
- S = (⅛, ¼), (¼, 0), (⅜, ¼), (½, 0), (⅝, ¼), (¾, 0), (⅞, ¼) : sommets d'encoche et unanimités 2, 3, 4 ;
- T = (0, 0), (¼, 0), (⅜, 0), (½, 0), (⅝, 0), (¾, 0), (1, 0) : tout sur le rail.

Puis e = 2t' − 1 et w = ((1 − d' − e)/2, d', (1 − d' + e)/2).

**Expression explicite par morceaux** [Fait démontré, calcul exact en fractions, V1.3 ; figure `fig3_deformation_B`]

| pièce | triangle source | t' = | d' = | det |
|---|---|---|---|---|
| 0 | D, S₀, S₁ | 5/3 t − 1/6 d − 1/6 | 4/3 t + 2/3 d − 1/3 | 4/3 |
| 1 | D, S₁, S₂ | t | −4t + 2d + 1 | 2 |
| 2 | D, S₂, S₃ | t | 2t + d − 1 | 1 |
| 3 | D, S₃, S₄ | t | −2t + d + 1 | 1 |
| 4 | D, S₄, S₅ | t | 4t + 2d − 3 | 2 |
| 5 | D, S₅, S₆ | 5/3 t + 1/6 d − 1/2 | −4/3 t + 2/3 d + 1 | 4/3 |

- Les moustaches (t ≤ ⅛ avec d = 2t, ou t ≥ ⅞ avec d = 2 − 2t) sont envoyées sur le sommet R ou A. Dans `straighten.py`, c'est l'effet de la projection des barycentriques négatives (`clip`).
- **Lecture.** Dans les pièces 1 à 4, la polarité t ne change pas, et seule la dispersion est relevée. Le redressement n'affecte la polarité que dans les deux pièces extrêmes.

**Proposition B1 (bijection, couverture, continuité).** [Fait démontré ; Vérifié numériquement V1.3–V1.4]

- Chaque pièce a un déterminant > 0.
- Deux pièces voisines coïncident sur leur rayon commun [D, S_i] (écart 7,8·10⁻¹⁶).
- Les triangles d'arrivée pavent T sans recouvrement.

σ est donc un homéomorphisme du polygone atteignable 𝒫 = (D, S₀, …, S₆) sur T. Numériquement, B(B⁻¹(x)) = x à 6,7·10⁻¹⁶ près, et toutes les préimages tombent dans la zone atteignable. B est donc une bijection des classes de Λ-équivalence (même (t, d_L)) qui tombent dans 𝒫 sur T, couverture 1,000.

**Elle n'est pas injective sur les classes des moustaches**, qui s'effondrent sur R ou A. Sur Δ⁴, les fibres sont de dimension 2 génériquement, et de dimension 3 sur les côtés hauts.

**Proposition B2 (masse effondrée).** [Vérifié numériquement V1.8 ; Fait démontré pour la dimension] Les moustaches sont de mesure nulle **dans le plan**, mais pas dans Δ⁴. Elles appartiennent au bord haut, dont la fibre est de dimension 3.

- Sous Dirichlet(1), P(B(p) = sommet Reject) = 0,25 % et P(= sommet Adopt) = 0,26 %. **B n'est donc pas absolument continue** : il y a des atomes aux sommets.
- 12,52 % de la masse reste exactement sur les côtés hauts (médiane extrême, rapport prop. 3).
- Exemples : (0,875 ; 0 ; 0 ; 0 ; 0,125) → (1, 0, 0), même point que l'unanimité 1, alors que A donne (0,75 ; 0,25 ; 0). Moitié 1/2 → (1, 0, 0) et moitié 4/5 → (0, 0, 1) : **B confond ½4·5 et l'unanimité 5.**
- **Cela contredit la passation du prototype**, qui présente les moustaches comme « de mesure nulle ». Elles le sont dans le plan, pas en probabilité.

**Proposition B3 (monotonie).** [Fait démontré ; V1.6]

- Un pas élémentaire de dominance (une masse ε du niveau k au niveau k+1) change F_k de −ε, donc (Δt, Δd) = (ε/4)·(1, ±2), parallèle aux côtés hauts.
- Le long de (1, ±2), dt'/dt vaut {4/3, 2} (pièce 0), 1 (pièces 1 à 4) et {2, 4/3} (pièce 5) : toujours > 0.
- Donc **e_B est strictement croissante** pour la dominance stochastique d'ordre 1, sauf sur les moustaches où elle est constante. On observe 0 baisse, et 0,3–0,5 % de cas inchangés.
- **Les composantes, en revanche, ne le sont pas.** w_A baisse dans 22–30 % des pas 3→4 et 4→5, alors que Leik brut était monotone composante par composante. Pour Leik brut, Δw_A = Δt − Δd/2 ≥ 0 puisque |Δd| = 2Δt.

**Proposition B4 (points remarquables).** [V1.5]

- Les unanimités 1..5 sont placées en 0, ¼, ½, ¾, 1 sur le rail : le rail Likert est conservé.
- Moitié 2/3 → (0,625 ; 0 ; 0,375) et moitié 3/4 → (0,375 ; 0 ; 0,625) : sur le rail.
- Moitié 1/2 → sommet R ; moitié 4/5 → sommet A.
- Bipolaire 1/5 → Debate. Bipolaire 2/4 → (¼, ½, ¼), distinct de 1/5 : l'intensité est gardée.
- Uniforme → (0,2 ; 0,6 ; 0,2), inchangé.
- Tout neutre → milieu du rail, préimage unique (d_L = 0 ⇒ unanimité).

**Intensité** [V1.7] : unanimités 4 et 5 distantes de 0,25 ; déplacement médian 0,156 quand on pousse l'intensité aux extrêmes. **Indifférence** : elle n'a pas de lecture en part de neutres, le neutre étant caché dans la fibre (rapport § 5.1).

**Densité** [V1.9, `fig4`] :

- elle est divisée par det (4/3, 2, 1, 1, 2, 4/3) selon la pièce, d'où les « rayons » visibles en figure 4 ;
- P(w_D ≥ 0,4) = 0,53 sous Dirichlet(1), contre 0,75 pour Leik brut et 0,65 pour A.

**Sensibilité** [V1.10] :

- |Δt| ≤ W₁/4 et |Δd| ≤ W₁/2 ; σ a des pièces de jacobien jusqu'à (1, 0 ; −4, 2) : B reste lipschitzienne ;
- rapport empirique : médiane 0,49, maximum 1,75 ;
- bruit ≈ 0,50–0,59/√n. La constante croît avec n parce qu'avec plus de votants, les points s'éloignent des moustaches et entrent dans les pièces de déterminant 2.

### b.3 Comparaison

| propriété | A (camps) | B (Leik redressé) |
|---|---|---|
| bijectivité | Δ⁴/π ≅ Δ² → T : **homéomorphisme** | Λ-classes de 𝒫 → T : homéomorphisme ; moustaches effondrées |
| couverture du triangle | 1,000 | 1,000 |
| atomes / masse au bord (Dir(1)) | 0 / 0 | **0,52 % aux sommets / 12,5 % sur les côtés hauts** |
| continuité, lipschitzienne | oui / oui | oui / oui |
| polarité e monotone (dominance d'ordre 1) | oui, non stricte (aveugle aux pas intra-camp) | oui, stricte hors moustaches |
| composantes monotones | non (47–52 % des pas centraux) | non (22–32 %) ; Leik brut : oui |
| intensité ±1 / ±2 | **perdue** (fibre de dimension 2) | gardée, sauf moustaches (½4·5 = U5) |
| rail Likert (5 repères) | **3 repères** | 5 repères |
| neutre / indifférence | axe explicite (n₀ > 1 − τ − δ) | caché dans la fibre |
| lecture des réglages | « camp minoritaire ≥ τ/2 » | aucune lecture verbale |
| bruit (écran, ×√n) | 0,69 | 0,50–0,59 |
| batterie de 18 cas types (V1.11) | 17/18 : (10,10,60,10,10) → debate (camp minoritaire exactement 20 % = τ/2) | 18/18 |
| dépend de K | formule pour tout K impair | sommets propres à K = 5 |
| postérieur exact (§ d) | **3 dimensions** : Dirichlet agrégée, certitude calculable par quadrature | 5 dimensions → Monte-Carlo |

---

## c. Recommandation

*[Choix de modélisation] : recommandation argumentée, pas une décision actée. Le choix reste à Yanis.*

**Recommandation : A pour la position et le verdict, l'intensité encodée autrement.**

**Pourquoi A.**

1. **Objet mathématique propre.** A est un quotient linéaire exact (contre, neutre, pour), suivi d'un homéomorphisme affine par morceaux, sans atome ni masse au bord. B est une déformation ad hoc propre à K = 5, avec des atomes (0,52 %) et des confusions affichées comme des unanimités : 87,5/12,5 aux pôles = unanimité 1.
2. **Réglages lisibles en mots.** « To debate : au moins τ/2 = 20 % des votants dans le camp minoritaire. » « To adopt : moins de 20 % contre et les pour devancent les contre d'au moins δ = 15 points. » « Indifferent : plus de 45 % de neutres. » Sous B, τ s'applique à une Leik déformée et n'a pas de lecture verbale.
3. **Moins d'erreurs et moins d'incertains** à toute taille d'échantillon (§ d) sur le générateur synthétique [Hypothèse/ouvert : dépend du générateur].
4. **Certitude calculable exactement.** Le postérieur de (g, n₀, f) est un Dirichlet à 3 paramètres, ce qui rend la certitude calculable sans Monte-Carlo, sans graine, et donc auditable (§ d.4).

**Ce que A coûte, et comment le compenser.**

- **L'intensité est invisible dans la position.** Proposition : l'encoder dans le point lui-même.
  - Anneau ou épaisseur : part d'avis « tout à fait » parmi les non-neutres, ι = (p₁ + p₅)/(p₁ + p₂ + p₄ + p₅).
  - Ou un tick sur le rail à la moyenne t.
  - Garder Leik et Gini dans la fiche, et la pilule Likert au survol (déjà prévue).
- **Le rail perd ses repères ¼ et ¾.** Cela va contre une décision UX validée : à soumettre explicitement. Une variante exploratoire **H** garde le débat 2·min(f, g) de A et place le reste selon t, w = ((1 − D)(1 − t), D, (1 − D)t) [V1.12, V2.1]. Bilan de H :
  - il rétablit les 5 repères du rail (rail couvert de 0 à 1) ;
  - mais il laisse 21 % de trous sur les côtés hauts (couverture 0,793 ; ce ne sont pas des encoches du rail) ;
  - il perd la monotonie de e (1,5 % des pas centraux, baisse ≤ 0,016) et la bijectivité ;
  - erreurs 0,203 / 0,063 à n = 15 (sans / avec Incertain), entre A et B.
  À garder en réserve, pas en premier choix.
- **Halos plus larges** (0,69/√n). Ils sont compensés par des frontières de verdict plus lisibles : l'erreur avec Incertain reste ≤ celle de B dès n = 40.

**Si B était retenu**, il faudrait au minimum :

- dire dans la fiche que la position est une Leik déformée ;
- traiter les moustaches, en affichant un marqueur « opposition minoritaire » quand le point brut est sur une moustache ;
- recalibrer τ et δ (déjà baissés de 0,45 à 0,40 dans la passation).

---

## d. Cadre statistique

### d.1 Deux cadres

- **Fréquentiste.**
  - Estimateur plug-in : p̂ = c/n, point affiché T(p̂), verdict v̂ = classify(T(p̂)).
  - Incertitude par **bootstrap** multinomial : S tirages c* ~ Mult(n, p̂). La « certitude » est la **fréquence de rééchantillonnage** f_B = #{classify(T(c*/n)) = v̂}/S.
  - Ce n'est pas une probabilité que le verdict soit vrai : c'est une stabilité sous rééchantillonnage.
- **Bayésien.**
  - Vraisemblance multinomiale, prior Dirichlet(α), postérieur **Dirichlet(c + α)**.
  - La certitude est la **probabilité a posteriori** P(classify(T(p)) = v̂ | c).
  - Deux priors : Jeffreys α = ½ (mesure de volume de Fisher–Rao, rapport § 1.1) ou uniforme α = 1.

**Définition proposée de la certitude** [Choix de modélisation] : cert(c) = P_{p ~ Dir(c + ½)}[classify(T(p), τ, δ) = classify(T(c/n), τ, δ)].

- Le point affiché et le verdict annoncé restent ceux des données (plug-in : « voici ce que disent les votes »). Le postérieur ne sert qu'à qualifier ce verdict.
- **Équivalence avec le verdict MAP** [Fait démontré] : avec un seuil conf > ½, si cert ≥ conf alors le verdict plug-in est forcément le mode a posteriori. Les verdicts affichés sont donc les mêmes avec la règle plug-in et avec la règle MAP. Numériquement, la couverture est identique (0,565 contre 0,565 pour A à n = 15).
- Le plug-in et le MAP ne diffèrent qu'à l'intérieur des « Uncertain » (0,7 % pour A, 9,2 % pour B à n = 15), donc dans la colonne « penchante ».

### d.2 État Incertain = option de rejet (Chow)

[Fait démontré : règle de Bayes avec option de rejet (Chow 1970, *IEEE Trans. Inf. Theory* 16(1), 41–46 ; référence non revérifiée en ligne ici)]

- Avec un coût 1 par verdict faux, 0 par verdict juste et c par « Incertain », la règle optimale annonce le verdict MAP si sa probabilité a posteriori est ≥ 1 − c, et s'abstient sinon.
- **certitude ≥ 0,8 ⇔ un Incertain coûte 1/5 d'une erreur.**
- Cette optimalité suppose que la certitude est une vraie probabilité, c'est-à-dire calibrée. C'est un argument pour le cadre bayésien et pour vérifier la calibration (d.3).

### d.3 Résultats numériques

[Vérifié numériquement V2.1–V2.2, `fig5_erreur_vs_n`, `fig9_calibration_n15`]

Protocole :

- 1 500 lois vraies tirées du générateur probit à 1 ou 2 camps (rapport, `common.population`) [Hypothèse/ouvert : générateur] ;
- un scrutin par loi et par n ;
- S = 600 tirages ;
- τ = 0,40, δ = 0,15, conf = 0,80 ;
- vérité = verdict de T(p vraie).

Erreur de verdict (part des verdicts faux) :

| n | A sans Incertain | A avec (Dir ½) : erreur / incertains | A bootstrap : erreur / incertains | B sans | B avec (Dir ½) | B bootstrap |
|---|---|---|---|---|---|---|
| 15 | 0,191 | **0,067 / 43 %** | 0,081 / 38 % | 0,231 | **0,061 / 50 %** | 0,084 / 43 % |
| 40 | 0,121 | 0,039 / 27 % | 0,040 / 28 % | 0,169 | 0,042 / 35 % | 0,043 / 34 % |
| 100 | 0,079 | 0,023 / 17 % | 0,027 / 17 % | 0,116 | 0,024 / 24 % | 0,024 / 24 % |
| 400 | 0,040 | 0,011 / 8 % | 0,012 / 8 % | 0,063 | 0,020 / 13 % | 0,021 / 12 % |

Lectures :

- **L'état Incertain divise l'erreur par 3 à 4**, ce qui confirme le rapport § 5.3 sur une autre transformation. Le prix est d'abstenir 43–50 % des propositions à n = 15.
- **Bootstrap contre Dirichlet.** À n = 15, le bootstrap est sur-confiant (certitude +0,03 en moyenne). Il annonce davantage de verdicts, avec plus d'erreurs (0,081–0,084 contre 0,061–0,067), et sa décision « affichée / incertain » diffère dans 6 % (A) à 13 % (B) des cas.
  - Cause [Fait démontré] : un niveau à 0 vote reste à 0 dans tous les rééchantillons, donc le bootstrap ne peut pas envisager un avis absent de l'échantillon.
  - Les deux cadres convergent dès n ≥ 100 (|Δ certitude| ≤ 0,016).
- **Influence du prior (n = 15).**
  - α = 1 ajoute 5 pseudo-votes (soit 1/3 de l'échantillon), α = ½ en ajoute 2,5.
  - α = 1 est sous-confiant : ECE 0,065–0,067 contre 0,017–0,026 pour α = ½, et 52–60 % d'incertains contre 44–50 %.
  - Le point a posteriori moyen s'écarte du plug-in de 0,079 (α = ½) contre 0,138 (α = 1) sous A, et de 0,056 contre 0,102 sous B : **raison de garder le point plug-in** et de n'utiliser le postérieur que pour la certitude.
  - À n = 400, le prior est indifférent (écart < 0,007).
- **Calibration.** Jeffreys est le mieux calibré. Dans la tranche [0,8 ; 0,9), la précision vaut 0,87 (A) et 0,85 (B) pour une certitude annoncée de 0,87 et 0,85 (V2.2) [Hypothèse/ouvert : la calibration dépend du générateur, la vraie population n'étant pas Dirichlet].

### d.4 Quel cadre pour un outil de décision collective ?

| critère | bootstrap | Dirichlet(½) |
|---|---|---|
| interprétabilité | « fréquence de stabilité », souvent mal lue comme une probabilité | « probabilité, sachant les votes, que le verdict soit le bon » : c'est ce que le public comprend |
| petites assemblées (n ≤ 40) | sur-confiant, aveugle aux niveaux vides | prudent, calibré sur le générateur |
| auditabilité | Monte-Carlo obligatoire | sous A : P[(g, n₀, f) ∈ région] avec (g, n₀, f) ~ Dir(c₁+c₂+1, c₃+½, c₄+c₅+1) (agrégation). C'est une intégrale 2D sur des polygones, **calculable par quadrature déterministe, sans graine** [Fait démontré pour l'agrégation ; calcul proposé, non implémenté] |
| reproductibilité | graine requise | graine requise sous B ; aucune sous A (quadrature) |
| choix arbitraire | aucun prior, mais le plug-in est un prior implicite (Dirac) | α à déclarer (Jeffreys : justification par invariance) |

**Recommandation** [Choix de modélisation] :

- **bayésien Dirichlet(c + ½)**, point affiché plug-in, certitude a posteriori, Incertain à 0,8 (Chow, c = 0,2) ;
- graine **par item**, `seed_item = H(seed, id, counts)` (rapport worker § 1.4), et S ≥ 2 000 si l'on reste en Monte-Carlo : l'écart-type Monte-Carlo de la certitude vaut alors 0,009, contre 0,058 avec les 48 échantillons du halo ;
- sous A, quadrature exacte ;
- le bootstrap reste un contrôle de robustesse hors produit.

---

## e. Règle de décision

`classify(w, τ, δ)` (autoconfig.py, à l'identique) :

1. si w_D ≥ τ → debate ;
2. sinon, si |e| < δ → indifferent ;
3. sinon, e > 0 → adopt, sinon reject.

`judge` : cert = part des échantillons de même verdict ; si cert < conf → uncertain (avec le verdict penchant) ; si n < minN → waiting.

**Géométrie** [Fait démontré ; Vérifié numériquement V3.1 ; `fig6_regions_decision`]

- **w_D = τ** est une droite parallèle au rail. La région Debate est le triangle homothétique de sommet Debate, de rapport 1 − τ, d'aire **(1 − τ)²** (0,36 aux défauts).
- **|e| < δ** est une bande entre deux droites parallèles à la médiane issue de Debate, coupées par w_D < τ : un parallélogramme d'aire **2δτ** (0,12) si δ ≤ 1 − τ.
- Adopt = Reject = (1 − (1 − τ)² − 2δτ)/2 = 0,26.
- MC : 0,3601 / 0,2594 / 0,2600 / 0,1204. Pour (0,41 ; 0,17) : 0,348 / 0,139.

**Lecture sous A** [Fait démontré] :

- Debate ⇔ min(f, g) ≥ τ/2 (vérifié exactement sur 300 000 lois) ;
- Indifferent ⇒ n₀ > 1 − τ − δ ;
- les frontières sont des droites dans Δ² des camps, donc des **polygones** de l'espace des camps.

**Sous B**, les frontières sont droites dans le triangle redressé, mais **affines par morceaux** dans le plan (t, d_L) de Leik.

**Conventions d'égalité** : ≥ pour τ, < pour δ.

**Cas limite à signaler** [Fait démontré] : avec δ = 0 et e = 0 exactement, `classify` rend **reject** (branche `else`). C'est une asymétrie : un verdict « adopt » ne peut jamais naître d'un e nul. Proposition : retourner indifferent si e = 0, ou interdire δ = 0 dans le slider.

---

## f. Auto-configuration des 4 réglages

### f.1 Pseudo-code exact

D'après `triangle-interactions/autoconfig.py`, relancé sur `data.json` : sortie **identique** à `auto.json` (V3.2).

```
entrée : J propositions {n_j, w_j (redressé), samples_j (48×3), cov_j (2×2, repère écran, côté 1)}
CONF ← 0,80                                   # fixe
gap(V, lo, hi, défaut) :
    v ← tri( (V ∪ {lo, hi}) ∩ [lo, hi] )
    candidats ← { (v[i+1] − v[i], (v[i] + v[i+1])/2) }
    choisir le candidat de largeur maximale (arrondie à 1e-4) ; à égalité, le milieu le plus proche du défaut
    renvoyer round(milieu, 2), candidats
τ ← gap({w_j,debate}, 0,30, 0,55, 0,40)
R ← { j : w_j,debate < τ }
δ ← gap({ |w_j,adopt − w_j,reject| : j ∈ R }, 0,05, 0,25, 0,15)
flou_j ← 2·sqrt(λ_max(cov_j))                 # « rayon 95 % »
pour chaque palier n distinct : med(n) ← médiane des flou_j de ce palier
minN ← plus petit n tel que med(n') ≤ δ pour tout palier n' ≥ n
minN ← 5·⌊minN/5⌋ si minN > plus petit palier, sinon 0
verdicts ← judge(p, τ, δ, CONF) pour n_j ≥ minN ; compteurs, certitude moyenne
```

**Complexité.** O(J log J) pour les deux tris, O(J) pour les flous (valeurs propres 2 × 2 en forme fermée), O(J·S) pour les verdicts. Le total est O(J log J + J·S), soit environ 1 500 opérations pour J = 30 et S = 48.

### f.2 Justification de chaque étape

[Choix de modélisation]

- **Ruptures naturelles.** Placer τ au milieu du plus grand trou garantit qu'aucune proposition n'est près de la ligne : le verdict est alors robuste aux petites variations du point.
- **Bornes [0,30 ; 0,55] et [0,05 ; 0,25].** Elles évitent les réglages absurdes (tout en Debate, pas de bande neutre).
- **Flou contre δ.** Une proposition dont le halo est plus large que la bande neutre ne peut pas être classée de façon stable : on n'affiche pas les petits paliers.
- **Certitude fixe à 0,8**, justifiée par d.2.

### f.3 Limites

[Vérifié numériquement V3.2–V3.6]

1. **Instabilité du plus grand trou.** Le trou retenu (largeur 0,048, milieu 0,411) ne bat le second (0,045, milieu 0,528) que de **0,003**.
   - Points remplacés par un de leurs 48 rééchantillons : τ ∈ {0,32 … 0,53}, avec 0,41 dans 6 cas sur 48 seulement ; δ ∈ [0,07 ; 0,23] ; **minN = 40 dans 16 cas sur 48, 150 dans 27, 400 dans 4**.
   - En retirant une proposition à la fois : τ = 0,41 dans 27 cas sur 30, 0,52 une fois.
   - **La suggestion est donc une propriété du bruit autant que des données.**
2. **Sur-ajustement au jeu courant.** τ et δ changent quand on ajoute une proposition, si bien que deux scrutins ne sont plus comparables. Les régions fixes ont l'avantage inverse (rapport worker § 4b).
3. **Unités.** Le flou est une distance à l'écran (côté = 1), alors que δ porte sur e = w_A − w_R. Un écart δ sur e ne déplace le point que de δ/2 à l'écran.
   - Le critère « flou ≤ δ » est donc **2 fois trop permissif** si l'on veut que le halo tienne dans la bande.
   - En unités de e, la demi-largeur à 95 % a une médiane de 0,141 contre un flou de 0,110.
   - En revanche, 2√λ_max approche bien le rayon empirique à 95 % : rapport médian 0,95. Pour une gaussienne 2D, la couverture est comprise entre 86,5 % (isotrope) et 95,4 % (dégénérée).
4. **Paliers trop petits.** Les médianes portent sur 3 ou 4 propositions ; d'où le flou à n = 100 (0,161) supérieur à celui de n = 60 (0,110). Le bruit dépend de la position autant que de n (hétéroscédasticité, rapport § 5.2).
5. **Dépendance à la transformation.** Mêmes comptes, transformation A : τ = 0,35, δ = 0,12, **minN = 150** (contre 0,41 / 0,17 / 40 sous B). Les verdicts ne concordent que dans 77 % des cas (V3.6).
6. **Le critère « certitude moyenne maximale » est dégénéré.** Sur la grille, son maximum est à la borne τ = 0,30 (0,912), contre 0,899 aux défauts et 0,888 à la suggestion. Il favorise mécaniquement les régions qui absorbent tout (V3.5).

### f.4 Améliorations proposées

[Choix de modélisation, non implémenté sauf mention]

- **Fisher–Jenks** (partition optimale 1D par programmation dynamique, Fisher 1958, Jenks 1967 ; références non revérifiées). À 2 classes, c'est Otsu : la coupure minimise la variance intra-classes, au lieu de dépendre d'un seul écart. Ici τ = 0,372 (V3.5).
- **Critère de stabilité.** N'afficher la suggestion que si le trou retenu dépasse le second d'une marge (par exemple ×1,5), ou si le même τ revient dans ≥ 80 % des rééchantillons du jeu (bootstrap de la suggestion). Sinon, garder les défauts.
- **Coût de décision.** Choisir minN comme le plus petit n où le risque de Chow attendu, erreur + c × part d'Incertain, passe sous une cible. Cela utilise les courbes de `fig5` plutôt que des médianes de flou sur 3 points. Par exemple, avec A et c = 0,2 : n = 15 → 0,038 + 0,2 × 0,435 = 0,125 ; n = 40 → 0,029 + 0,2 × 0,272 = 0,083.
- **Unités cohérentes.** Comparer la demi-largeur à 95 % de e (en unités de e) à δ, et la demi-largeur de w_D à la distance au seuil τ.
- **Défauts sémantiques plutôt qu'ajustés** (sous A) : τ = 0,40 (« un camp minoritaire d'au moins 20 % ») et δ = 0,15 (« une avance d'au moins 15 points »). Le bouton IA ne proposerait un écart que s'il est stable au sens ci-dessus.

---

## g. Perspectives : co-clustering et HDBSCAN

[Repris du rapport worker § 4, non refait ici]

**Co-clustering** (latent block model ; `LatentBlockModel`, `MixedMembershipBlockModel` existent dans `civiqhub_selene.blocks`).

- Ce qu'il apporterait :
  - un triangle par groupe de votants ;
  - la décomposition d'un « To debate » en blocs cohérents (adopté par un groupe, rejeté par l'autre) ;
  - le repérage de **propositions ponts**, adoptées dans tous les groupes.
- C'est la seule voie identifiable vers les « camps ». D'un histogramme seul, un mélange de G multinomiales a G(K−1) + G − 1 paramètres pour K − 1 = 4 degrés de liberté : il n'est jamais identifiable [Fait démontré, rapport § 3].
- Conditions :
  - votes individuels stockés côté privé (option A du schéma) ;
  - choix du nombre de groupes ;
  - alignement des groupes entre calculs ;
  - incertitude d'appartenance, que le halo Dirichlet par groupe ignore.

**HDBSCAN : jamais comme critère de verdict.**

- Sur des données **sans structure** (Dirichlet(1), J = 100, `min_cluster_size` = 5), il trouve ≥ 2 « clusters » dans **100 %** des tirages (3 à 3,9 en moyenne selon le plan). Avec `allow_single_cluster=True`, il n'en trouve qu'un dans 20 tirages sur 20.
- À n = 15, il découpe le réseau des histogrammes (87 clusters pour 1 000 propositions).
- Un cluster sur deux est un artefact de la masse collée au bord haut de Leik (87 % de ses points), soit la prop. B2 ci-dessus.
- Sa place : exploration hors produit, dans l'espace 4D des cumulées F (métrique W₁), calibrée contre un nul simulé.

**Confidentialité** (conditions pour l'une ou l'autre méthode) :

- ne publier que des agrégats ;
- aucune appartenance individuelle exposée (`group_memberships` reste dans la file privée du worker) ;
- un plancher d'effectif par cellule (groupe, item) au moins égal à `min_publishable_votes` ;
- une protection contre les attaques par différence entre deux instantanés, avec un plancher sur les variations publiées.

---

## h. Ce que civiqhub-selene doit exposer

*Tous les noms ci-dessous sont **proposés** : rien n'existe encore, sauf mention « existe ».*

```
counts (VoteCounts, existe)
  └─ shares / cumulative_shares (existe, Fraction)                     p, F
      └─ mean_position(c) → t ; leik(c) ; gini(c) ; camps(c) → (g, n0, f)      [proposé, exact]
          └─ measures : leik, gini, neutral_share, intensity_share ι, agreement_a (van der Eijk), n_modes
          └─ triangle_weights(c, projection="camps"|"leik_straightened") → (w_R, w_D, w_A)   [proposé]
               camps_weights(c) (A) ; leik_weights(c) puis straighten_leik(w) (B, K = 5 seulement)
          └─ posterior_verdict(c, tau, delta, prior=1/2, method="quadrature"|"monte_carlo", draws, seed_item)
               → verdict, leaning, certainty, probabilities{debate, adopt, reject, indifferent}, samples (≤ 48, affichage)
          └─ classify(w, tau, delta) ; judge(certainty, conf, n, min_votes) → to_adopt|to_debate|to_reject|indifferent|uncertain|waiting
      └─ suggest_settings(VerdictSet) → {tau, delta, certainty, min_votes, stable: bool, scan_tau, scan_delta}
```

**Estimateur** : `RegimeTriangle(Estimator[HistogramSet, VerdictSet])` (proposé ; `Estimator` existe dans `civiqhub_selene/estimator.py`).

- `name = "regime_triangle"`, `stochastic` = vrai seulement en Monte-Carlo.
- `generator` = « PCG64 » ou « MT19937 » selon l'emplacement (rapport worker § 1.1).
- Absences par item : `Unavailable`, `NO_VOTES`.

**Provenance à publier avec chaque résultat** (`Provenance` existe) :

- version du moteur, version de la méthode et de la projection (`camps` / `leik_straightened`) ;
- prior α ;
- τ, δ, conf, minN effectifs ;
- graine de base et règle de graine par item, ou mention `quadrature` ;
- nombre de tirages ;
- `input_fingerprint` (`HistogramSet.fingerprint()`, trié par id) et `content_fingerprint` du contrat (SHA-256 du JSON canonique, existe dans `services/api/.../adapters/base.py`).

**Transparence au public** : la fiche d'une proposition doit pouvoir dérouler la chaîne counts → p → (g, n₀, f) ou (t, d_L) → w → verdict → certitude, avec les valeurs exactes (fractions sérialisées à 12 chiffres significatifs).

---

## Annexe : fichiers

- `docs/dossier-mathematique.md` (ce document), `docs/resultats.txt` (toutes les sorties citées, sections V1.0 à V3.6), `docs/bibliographie.md` et `docs/references.bib`.
- `scripts/` : `geom.py`, `v1_transformations.py`, `v2_statistique.py`, `v3_decision_autoconfig.py`, `figures_geometrie.py`, `run_all.py` pour le dossier ; `figures_poster.py`, `hero_svg.py`, `build_poster.py` pour le poster ; `proto/` (auto-configuration du prototype, données synthétiques).
- `figures/dossier/` (PNG 200 dpi + SVG, fond blanc, police Inter) :
  1. `fig1_leik_encoches` : image de Δ⁴ par Leik, 4 encoches, moustaches ;
  2. `fig2_points_remarquables_A_B` : Leik brut, A, B, avec points remarquables ;
  3. `fig3_deformation_B` : éventail et grille déformée de B ;
  4. `fig4_densites_induites` : densités sous Dirichlet(1) ;
  5. `fig5_erreur_vs_n` : erreur selon n, avec et sans Incertain, bootstrap contre Dirichlet ;
  6. `fig6_regions_decision` : régions τ / δ ;
  7. `fig7_autoconfig` : les trois étapes de l'auto-configuration ;
  8. `fig8_halos_n40` : halos postérieurs à n = 40 ;
  9. `fig9_calibration_n15` : calibration à n = 15.

**Références.** Celles du rapport et de `litterature.md` (Leik 1966, Blair & Lacy 2000, Tastle & Wierman 2007, van der Eijk 2001, Esteban & Ray 1994, Vallender 1974). Chow (1970) et Fisher (1958), *JASA* 53, ont été vérifiés ensuite (voir `bibliographie.md`) ; Jenks (1967) reste non vérifié, Fisher (1958) couvre le besoin. Résultat classique utilisé : propriété d'agrégation de la loi de Dirichlet.
