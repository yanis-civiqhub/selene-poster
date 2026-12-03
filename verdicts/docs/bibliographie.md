# Bibliographie du poster « triangle des verdicts » de SELENE

*Recherche bibliographique du 2026-12-03. Lecture préalable : `regimes-collectifs/litterature.md`, `regimes-collectifs/formalisation/rapport.md`, `regimes-collectifs/note-regimes-collectifs.md`, `worker-triangle/analyse-civiqhub-selene.md` (§ 4 co-clustering / HDBSCAN), `selene-poster/sections/c5_references.tex`. Fichier BibTeX associé : `references.bib` (mêmes clés, références vérifiées seulement).*

## Méthode et légende

- **vérifié** : la notice (auteurs, titre, revue, volume, numéro, pages, année, DOI) a été lue **pendant cette session** dans la base Crossref (`api.crossref.org/works/<DOI>`), sur la page de l'éditeur, sur RePEc/IDEAS, sur arXiv ou sur le dépôt institutionnel. La source de la vérification est indiquée entre crochets.
- **vérifié (notice)** : la notice est vérifiée, mais le **contenu** cité (formule, résultat) vient de `litterature.md`, du rapport ou de ma connaissance du texte, sans relecture du plein texte dans cette session. Il faut relire le passage avant de le citer mot pour mot sur le poster.
- **non vérifié** : notice non trouvée ou incomplète dans cette session. **Pas proposée pour le poster.**
- Crossref et DBLP n'étaient pas joignables en direct par `curl` (proxy) ; Crossref l'était via la récupération web, une notice à la fois. DBLP n'a pas été utilisé.
- « Section » renvoie aux blocs du poster proposés ici : **[A] Problème et triangle**, **[B] Mesures ordinales (axes)**, **[C] Choix social et délibération**, **[D] Incertitude et état « Incertain »**, **[E] Ce que la carte ne voit pas (modèles latents, bimodalité, clustering)**, **[F] Dataviz et design produit**, **[G] Auto-configuration des seuils**.

---

## 1. Mesures d'accord, de dispersion et de polarisation ordinales

### 1.1 Leik (1966) — vérifié [Crossref]
Leik, R. K. (1966). A measure of ordinal consensus. *The Pacific Sociological Review*, 9(2), 85–90. doi:10.2307/1388242
- **Apport.** Première mesure de consensus ordinal fondée sur les fréquences cumulées : D = 2Σ min(F_c, 1−F_c)/(K−1). C'est l'axe « dissensus » du triangle Leik de SELENE (rapport, prop. 5 : le triangle est l'image affine du plan (moyenne, Leik)). Le rapport montre aussi que Leik = 2/(K−1) · W1(p, unanimités) : c'est le pont avec le transport optimal.
- **Section.** [B] (définition de l'axe), [A] (le triangle comme changement de coordonnées).
- **Résultat utilisable.** Leik vaut 0 à l'unanimité et 1 pour la scission 50/50 aux extrêmes ; Unif (K = 5) = 0,60.
- **Correction vs `litterature.md`.** Le DOI JSTOR 10.2307/1388242 manquait ; la notice n'y était vérifiée que par la bibliographie du paquet `agrmt`. Elle est maintenant confirmée par Crossref.

### 1.2 Tastle & Wierman (2007) — vérifié [Crossref]
Tastle, W. J. & Wierman, M. J. (2007). Consensus and dissention: A measure of ordinal dispersion. *International Journal of Approximate Reasoning*, 45(3), 531–545. doi:10.1016/j.ijar.2006.06.024
- **Apport.** Mesure de consensus Cns = 1 + Σ p_i log₂(1 − |i − μ|/(K−1)), très citée en management et en sciences de la décision. Elle vaut 1 à l'unanimité et 0 sur la scission extrême, mais dépend de la moyenne (hypothèse d'équidistance). Utile comme comparaison : c'est la mesure que les relecteurs « décision collective » connaissent.
- **Section.** [B] (tableau comparatif des mesures).
- **Résultat.** Unif (K = 5) : 1 − Cns = 0,57 (calcul de `litterature.md`).
- **Correction.** DOI absent de `litterature.md` ; ajouté.

### 1.3 van der Eijk (2001) — vérifié [Crossref]
van der Eijk, C. (2001). Measuring agreement in ordered rating scales. *Quality and Quantity*, 35(3), 325–341. doi:10.1023/A:1010374114305
- **Apport.** L'agrément A ∈ [−1, 1] est la seule mesure classique qui place l'uniforme **au milieu** (A = 0) entre consensus (A = 1) et polarisation (A = −1). Il sert de descripteur de forme pour distinguer, **dans la zone « To debate »**, « deux camps » (A < 0) et « opinions dispersées » (A ≈ 0) (note, recommandation ; contrat du worker, champ `measures.agreement_a`).
- **Section.** [B] et [E] (lever l'ambiguïté du sommet « débat »).
- **Résultat.** Unif → 0, Bip → −1.

### 1.4 Blair & Lacy (2000) — vérifié [Crossref]
Blair, J. & Lacy, M. G. (2000). Statistics of ordinal variation. *Sociological Methods & Research*, 28(3), 251–280. doi:10.1177/0049124100028003001
- **Apport.** Mesure l² = 1 − Σ(F_c − ½)²/((K−1)/4), écrite sur les cumulées. Une fois normalisée, elle est **identique** à l'écart moyen de Gini (GMD) normalisé : l'axe « Gini » de SELENE est une mesure publiée sous trois noms (Blair–Lacy, Berry–Mielke, Leti).
- **Section.** [B].
- **Résultat.** GMD = E|X − Y| = Σ 2F_c(1 − F_c) (identité démontrée dans le rapport, § 1.3).

### 1.5 Berry & Mielke (1992) — vérifié [Crossref]
Berry, K. J. & Mielke, P. W., Jr. (1992). Assessment of variation in ordinal data. *Perceptual and Motor Skills*, 74(1), 63–66. doi:10.2466/pms.1992.74.1.63
- **Apport.** Indice IOV, égal au GMD normalisé et au l² de Blair–Lacy. À citer avec Blair & Lacy pour l'axe Gini.
- **Section.** [B] (en note).

### 1.6 Kvålseth (1995) — vérifié [Crossref]
Kvålseth, T. O. (1995). Coefficients of variation for nominal and ordinal categorical data. *Perceptual and Motor Skills*, 80(3), 843–847. doi:10.2466/pms.1995.80.3.843
- **Apport.** Coefficient de variation ordinal, transformation monotone de l'IOV (selon l'implémentation `agrmt`, formule non relue dans le texte). Ne change pas le classement : utile seulement pour l'exhaustivité.
- **Section.** Hors poster (peut figurer dans un tableau d'annexe).

### 1.7 Esteban & Ray (1994) — vérifié [Crossref, RePEc]
Esteban, J.-M. & Ray, D. (1994). On the measurement of polarization. *Econometrica*, 62(4), 819–851. doi:10.2307/2951734
- **Apport.** Fondation axiomatique de la distinction **dispersion ≠ polarisation** (identification / aliénation). C'est l'argument théorique du sommet « To debate » : une distribution bimodale est « plus en débat » qu'une distribution uniforme, alors que les mesures d'inégalité les confondent ou les inversent.
- **Section.** [B] (encadré « dispersion vs polarisation »).
- **Résultat (vérifié (notice), contenu repris de `litterature.md`).** Passer d'une distribution uniforme à deux pics peut augmenter la polarisation tout en diminuant l'inégalité de Lorenz. Paramètre α ∈ (0 ; ≈ 1,6].
- Crossref ne donne que la page de début (819) ; la fin 851 est confirmée par RePEc (« p. 819–51 »).

### 1.8 Duclos, Esteban & Ray (2004) — vérifié [Crossref]
Duclos, J.-Y., Esteban, J. & Ray, D. (2004). Polarization: concepts, measurement, estimation. *Econometrica*, 72(6), 1737–1772. doi:10.1111/j.1468-0262.2004.00552.x
- **Apport.** Version continue et estimation statistique (avec inférence) de la polarisation. Pertinence faible pour 5 niveaux discrets ; à citer seulement si le poster discute l'estimation de la polarisation.
- **Section.** Facultatif [B].

### 1.9 Allison & Foster (2004) — vérifié [Crossref]
Allison, R. A. & Foster, J. E. (2004). Measuring health inequality using qualitative data. *Journal of Health Economics*, 23(3), 505–524. doi:10.1016/j.jhealeco.2003.10.006
- **Apport.** Montre que, sur des données ordinales, les classements d'inégalité fondés sur la moyenne dépendent de l'échelle cardinale choisie, et propose un ordre partiel de dispersion **autour de la médiane**. C'est la justification la plus solide pour séparer **position** et **dispersion** avec des quantités purement ordinales (cumulées, médiane), ce que fait le triangle.
- **Section.** [B] (pourquoi on ne prend pas le Gini relatif), [A].
- **Correction.** DOI absent de `litterature.md` (seul le PII) ; ajouté. Le contenu y était marqué [F] ; il reste à relire dans le texte avant citation directe.

### 1.10 Abul Naga & Yalcin (2008) — vérifié [Crossref]
Abul Naga, R. H. & Yalcin, T. (2008). Inequality measurement for ordered response health data. *Journal of Health Economics*, 27(6), 1614–1625. doi:10.1016/j.jhealeco.2008.07.015
- **Apport.** Famille paramétrique I_{a,b} cohérente avec l'ordre d'Allison–Foster ; pour a = b = 1 elle coïncide avec Leik (identité vérifiée numériquement dans `litterature.md`). Les poids a, b pondèrent l'étalement sous et au-dessus de la médiane : piste pour un dissensus asymétrique (« côté rejet » vs « côté adoption »).
- **Section.** [B] (note : « Leik = Abul Naga–Yalcin(1,1) »).

### 1.11 Apouey (2007) — vérifié [Crossref]
Apouey, B. (2007). Measuring health polarization with self-assessed health data. *Health Economics*, 16(9), 875–894. doi:10.1002/hec.1284
- **Apport.** Mesures de **polarisation** ordinales, fondées sur la médiane, indépendantes du codage. La famille de type 1 − c·Σ|F_c − ½|^α contient Leik (α = 1) et le GMD (α = 2) : elle unifie les deux variantes du triangle. **La formule exacte n'a pas été relue** (marquée [F] dans `litterature.md`) : à vérifier dans le texte avant de l'écrire sur le poster.
- **Section.** [B].

### 1.12 Koudenburg, Kiers & Kashima (2021) — vérifié [Crossref]
Koudenburg, N., Kiers, H. A. L. & Kashima, Y. (2021). A new opinion polarization index developed by integrating expert judgments. *Frontiers in Psychology*, 12, 738258. doi:10.3389/fpsyg.2021.738258
- **Apport.** Indice de polarisation pour échelles de type Likert calibré sur des jugements d'experts ; d'après le résumé (cité dans `litterature.md`), il prédit les jugements experts mieux que l'écart-type, van der Eijk et Esteban–Ray. C'est le travail empirique le plus proche du besoin « qu'est-ce qu'un vrai débat ? ». Formule non lue.
- **Section.** [B] ou [E] (perspective : calibrer les seuils τ, δ sur des jugements humains).

### 1.13 DiMaggio, Evans & Bryson (1996) — vérifié [Crossref]
DiMaggio, P., Evans, J. & Bryson, B. (1996). Have Americans' social attitudes become more polarized? *American Journal of Sociology*, 102(3), 690–755. doi:10.1086/230995
- **Apport.** Référence classique en sociologie de l'opinion : sépare dispersion, bimodalité (kurtosis), contrainte et consolidation. Montre que la question « polarisation » se pose en plusieurs dimensions, ce qui justifie un second descripteur dans la zone « débat ».
- **Section.** [B] (facultatif).
- Le titre Crossref porte la coquille « American's » ; la forme publiée est « Americans' ».

### 1.14 Pfister et al. (2013) — vérifié [Crossref]
Pfister, R., Schwarz, K. A., Janczyk, M., Dale, R. & Freeman, J. B. (2013). Good things peak in pairs: a note on the bimodality coefficient. *Frontiers in Psychology*, 4, 700. doi:10.3389/fpsyg.2013.00700
- **Apport.** Seuil 5/9 du coefficient de bimodalité et ses limites. Sur K = 5, l'uniforme dépasse ce seuil : c'est un **contre-exemple** utile (« le BC classe l'uniforme bimodal »).
- **Section.** [E] (ce qu'il ne faut pas faire). Le numéro d'article 700 vient de `litterature.md` et de l'URL Frontiers ; Crossref ne l'affiche pas.

---

## 2. Choix social computationnel, consensus et délibération

### 2.1 Brandt, Conitzer, Endriss, Lang & Procaccia (dir.) (2016) — vérifié [Crossref]
Brandt, F., Conitzer, V., Endriss, U., Lang, J. & Procaccia, A. D. (dir.) (2016). *Handbook of Computational Social Choice*. Cambridge University Press. doi:10.1017/CBO9781107446984
- **Apport.** Référence de cadrage pour le champ COMSOC : SELENE ne fait pas de l'agrégation au sens d'Arrow (classement), mais de la **classification d'un profil de jugements** en trois verdicts. Le manuel situe cette différence.
- **Section.** [C] (une ligne de contexte).

### 2.2 Balinski & Laraki (2007) — vérifié [Crossref]
Balinski, M. & Laraki, R. (2007). A theory of measuring, electing, and ranking. *PNAS*, 104(21), 8720–8725. doi:10.1073/pnas.0702634104

### 2.3 Balinski & Laraki (2011) — vérifié [Crossref]
Balinski, M. & Laraki, R. (2011). *Majority Judgment: Measuring, Ranking, and Electing*. MIT Press. doi:10.7551/mitpress/9780262015134.001.0001

### 2.4 Balinski & Laraki (2014) — vérifié [Crossref]
Balinski, M. & Laraki, R. (2014). Judge: Don't vote! *Operations Research*, 62(3), 483–511. doi:10.1287/opre.2014.1269
- **Apport (2.2–2.4).** Le jugement majoritaire agrège des **mentions ordinales** (une échelle commune de type Likert) par la **médiane** (« mention majoritaire »). C'est le voisin le plus direct de SELENE en choix social : même donnée d'entrée (une distribution ordinale par proposition), même refus de la moyenne cardinale. Différence à dire sur le poster : le jugement majoritaire **classe** des candidats par leur médiane, SELENE **qualifie** chaque proposition par sa position et son dissensus, et refuse de trancher quand le dissensus est fort (« To debate »).
- **Section.** [C] (encadré « voisins »). Citer le PNAS 2007 (court) ou le livre 2011.

### 2.5 Small, Bjorkegren, Erkkilä, Shaw & Megill (2021) — vérifié [page éditeur, PDF]
Small, C., Bjorkegren, M., Erkkilä, T., Shaw, L. & Megill, C. (2021). Polis: Scaling deliberation by mapping high dimensional opinion spaces. *Recerca. Revista de Pensament i Anàlisi*, 26(2), 1–26. doi:10.6035/recerca.5516
- **Apport.** L'outil de délibération de référence (vTaiwan, etc.). Pipeline vérifié dans le PDF : votes +1/−1/0, ACP en 2D, k-means (K de 2 à 5 choisi par la silhouette), puis un **consensus informé par les groupes** qui privilégie les énoncés approuvés par tous les groupes. SELENE en diffère sur trois points à afficher : votes à 5 niveaux (et non 3), carte **par proposition** (et non par votant), verdict explicite avec incertitude.
- **Section.** [C].
- **Note.** La notice Crossref ne liste que le premier auteur et le titre espagnol ; les cinq auteurs, le volume 26(2) et les pages 1–26 sont confirmés par la page de la revue et l'en-tête du PDF.

### 2.6 Small et al. (2023) — vérifié [arXiv]
Small, C. T., Vendrov, I., Durmus, E., Homaei, H., Barry, E., Cornebise, J., Suzman, T., Ganguli, D. & Megill, C. (2023). Opportunities and risks of LLMs for scalable deliberation with Polis. arXiv:2306.11932.
- **Apport.** Contexte récent (modèles de langage et délibération). Prépublication, pas de revue.
- **Section.** Facultatif [C].

### 2.7 Wojcik et al. (2022) — vérifié [arXiv]
Wojcik, S., Hilgard, S., Judd, N., Mocanu, D., Ragain, S., Hunzaker, M. B. F., Coleman, K. & Baxter, J. (2022). Birdwatch: Crowd wisdom and bridging algorithms can inform understanding and reduce the spread of misinformation. arXiv:2210.15723.
- **Apport.** Community Notes (ex-Birdwatch) : un modèle de factorisation matricielle retient les notes jugées utiles **par des utilisateurs de points de vue différents** (« bridging-based ranking »). Même intuition que « To adopt » = accord **transversal**, mais SELENE la lit sur l'histogramme, pas sur une factorisation.
- **Section.** [C].

### 2.8 Ovadya & Thorburn (2023) — vérifié [arXiv]
Ovadya, A. & Thorburn, L. (2023). Bridging systems: Open problems for countering destructive divisiveness across ranking, recommenders, and governance. arXiv:2301.09976.
- **Apport.** Synthèse sur les « bridging systems » (systèmes qui augmentent la compréhension mutuelle à travers les clivages). Cadre conceptuel pour présenter « To debate » non comme un échec mais comme une **information** qui oriente la délibération.
- **Section.** [C].

### 2.9 Hsiao, Lin, Tang, Narayanan & Sarahe (2018) — vérifié [RePEc/SocArXiv]
Hsiao, Y. T., Lin, S.-Y., Tang, A., Narayanan, D. & Sarahe, C. (2018). vTaiwan: An empirical study of open consultation process in Taiwan. SocArXiv. doi:10.31235/osf.io/xyhft
- **Apport.** Référence académique (prépublication) sur vTaiwan, processus de consultation visant un « rough consensus ». Le résumé ne mentionne pas Polis ; ne pas lui attribuer de résultat sur Polis.
- **Section.** Facultatif [C].

### 2.10 Alcalde-Unzu & Vorsatz (2013) — vérifié [RePEc, Springer]
Alcalde-Unzu, J. & Vorsatz, M. (2013). Measuring the cohesiveness of preferences: an axiomatic analysis. *Social Choice and Welfare*, 41(4), 965–988. doi:10.1007/s00355-012-0716-9
- **Apport.** Mesures axiomatiques de la « cohésion » (consensus) d'un profil de **préférences** (classements). Montre que le problème « mesurer le consensus » existe en COMSOC, mais sur des ordres de préférence, pas sur des jugements Likert : bon pont disciplinaire, lien technique modéré.
- **Section.** [C] (une ligne).

### 2.11 Bosch (2006) — vérifié [dépôt Tilburg]
Bosch, R. (2006). *Characterizations on voting rules and consensus measures*. Thèse de doctorat, Tilburg University (soutenue le 20 janvier 2006).
- **Apport.** Origine de l'approche axiomatique des « consensus measures » en choix social (reprise par Alcalde-Unzu & Vorsatz, Hashemi & Endriss).
- **Section.** Hors poster (citer plutôt 2.10 ou 2.13, publiés).
- **Correction.** La demande la datait de 2005 avec le titre « Characterizations **of** … » : le dépôt de Tilburg donne « Characterizations **on** voting rules and consensus measures », date de soutenance 2006.

### 2.12 García-Lapresta & Pérez-Román (2011) — vérifié [doi.org / Springer]
García-Lapresta, J. L. & Pérez-Román, D. (2011). Measuring consensus in weak orders. In E. Herrera-Viedma et al. (dir.), *Consensual Processes*, Studies in Fuzziness and Soft Computing 267 (pp. non confirmées). Springer. doi:10.1007/978-3-642-20533-0_13
- **Apport.** Mesures de consensus fondées sur des distances entre ordres faibles. Même remarque que 2.10 : lien disciplinaire, pas technique.
- **Section.** Facultatif [C]. Pages non confirmées.

### 2.13 Hashemi & Endriss (2014) — vérifié [bib de l'auteur, DOI IOS Press]
Hashemi, V. & Endriss, U. (2014). Measuring diversity of preferences in a group. In *Proceedings of the 21st European Conference on Artificial Intelligence (ECAI 2014)*. IOS Press. doi:10.3233/978-1-61499-419-0-423
- **Apport.** Mesures de diversité de préférences en COMSOC, avec axiomes. Lien analogue à 2.10. Pages non relevées (le DOI suggère p. 423).
- **Section.** Facultatif [C].

### 2.14 Dryzek & List (2003) — vérifié [Crossref]
Dryzek, J. S. & List, C. (2003). Social choice theory and deliberative democracy: A reconciliation. *British Journal of Political Science*, 33(1), 1–28. doi:10.1017/S0007123403000012
- **Apport.** Texte de référence qui articule agrégation (choix social) et délibération : la délibération peut structurer les préférences et rendre l'agrégation possible. Justifie le **rôle de SELENE** : agréger quand c'est légitime (« adopt / reject »), renvoyer à la délibération sinon (« debate »).
- **Section.** [C] (phrase d'ouverture du bloc).

### 2.15 List, Luskin, Fishkin & McLean (2013) — vérifié [Crossref]
List, C., Luskin, R. C., Fishkin, J. S. & McLean, I. (2013). Deliberation, single-peakedness, and the possibility of meaningful democracy: Evidence from deliberative polls. *The Journal of Politics*, 75(1), 80–95. doi:10.1017/S0022381612000886
- **Apport.** Preuve empirique que la délibération augmente la proximité au profil unimodal (« single-peaked »). Écho direct au descripteur de forme (unimodal vs bimodal) dans la zone « débat » : on peut suivre une proposition qui migre de « To debate » vers un sommet après délibération.
- **Section.** [C] ou [E].

### 2.16 Tessler et al. (2024) — vérifié [Crossref]
Tessler, M. H., Bakker, M. A., Jarrett, D., Sheahan, H., Chadwick, M. J., et al. (12 auteurs) (2024). AI can help humans find common ground in democratic deliberation. *Science*, 386(6719), eadq2852. doi:10.1126/science.adq2852
- **Apport.** Contexte récent : médiation par IA pour trouver un terrain d'entente. Utile pour situer le poster dans l'actualité, pas pour la méthode.
- **Section.** Facultatif [C].

### 2.17 Saari (1995) — vérifié [Springer]
Saari, D. G. (1995). *Basic Geometry of Voting*. Springer. doi:10.1007/978-3-642-57748-2
- **Apport.** Géométrie des profils de vote (simplexes, triangle de représentation pour 3 candidats). **Lien faible** : chez Saari, le triangle représente des classements de 3 candidats ; chez SELENE, il représente une distribution de jugements sur une proposition. À ne citer que pour l'analogie « la géométrie rend le vote lisible ».
- **Section.** Hors poster ou note [A].

---

## 3. Géométrie : simplexe, compositionnel, transport optimal, information

### 3.1 Aitchison (1982) — vérifié [Crossref]
Aitchison, J. (1982). The statistical analysis of compositional data. *Journal of the Royal Statistical Society: Series B*, 44(2), 139–160. doi:10.1111/j.2517-6161.1982.tb01195.x

### 3.2 Aitchison (1986) — vérifié [Crossref]
Aitchison, J. (1986). *The Statistical Analysis of Compositional Data*. Chapman & Hall (réédition Springer Netherlands, doi:10.1007/978-94-009-4109-0).
- **Apport (3.1–3.2).** Cadre classique des données sur le simplexe (log-ratios). **Utile comme repoussoir argumenté** : le rapport montre que la géométrie d'Aitchison est **inadaptée** ici, parce que toute catégorie vide (fréquente à n = 15) est à distance infinie et que la métrique ignore l'ordre des niveaux. Le poster peut l'écrire en une ligne.
- **Section.** [A] (encadré « quelle géométrie ? »).
- La notice Crossref du livre est celle de Springer Netherlands (1986) ; l'éditeur d'origine est Chapman & Hall.

### 3.3 Vallender (1974) — vérifié [Crossref]
Vallender, S. S. (1974). Calculation of the Wasserstein distance between probability distributions on the line. *Theory of Probability & Its Applications*, 18(4), 784–786. doi:10.1137/1118101 (original russe : *Teor. Veroyatnost. i Primenen.* 18(4), 1973).
- **Apport.** Résultat-clé du poster : sur la droite, **W1(p, q) = ∫|F − G|**, donc sur K niveaux, W1 = Σ_c |F_c − G_c| (norme ℓ1 des cumulées). Cela fonde : (i) la carte des cumulées comme bonne carte ordinale, (ii) Leik = distance de transport à l'unanimité la plus proche (rapport, prop. 4), (iii) la moyenne comme W1 au rejet unanime.
- **Section.** [A] (cœur géométrique).
- **Correction.** Le rapport écrit « Vallander (1973) » : Crossref orthographie « **Vallender** » et date la traduction anglaise de **1974** (volume 18, daté 1973 en russe). Citer « Vallender 1974 » avec le volume 18(4).

### 3.4 Villani (2009) — vérifié [Crossref]
Villani, C. (2009). *Optimal Transport: Old and New*. Grundlehren der mathematischen Wissenschaften 338. Springer. doi:10.1007/978-3-540-71050-9
- **Apport.** Référence générale du transport optimal. Le numéro de série 338 vient de ma connaissance et n'apparaît pas dans la notice Crossref lue : l'omettre ou le vérifier.
- **Section.** [A] (une des deux références générales ; préférer 3.5, plus orientée calcul).

### 3.5 Peyré & Cuturi (2019) — vérifié [Crossref]
Peyré, G. & Cuturi, M. (2019). Computational optimal transport: With applications to data science. *Foundations and Trends in Machine Learning*, 11(5–6), 355–607. doi:10.1561/2200000073
- **Apport.** Référence moderne et accessible ; contient la forme fermée 1-D (via les quantiles / cumulées). Bonne référence unique pour « W1 en 1-D = ℓ1 des cumulées » si l'on ne veut pas citer Vallender seul.
- **Section.** [A].

### 3.6 Amari (2016) — vérifié [Crossref]
Amari, S. (2016). *Information Geometry and Its Applications*. Applied Mathematical Sciences. Springer Japan. doi:10.1007/978-4-431-55978-8
- **Apport et honnêteté du lien.** Le lien est **réel mais secondaire** : le rapport utilise la métrique de Fisher–Rao (p ↦ 2√p, sphère) pour dessiner l'**incertitude** (régions de confiance quasi isotropes), et le volume de Fisher normalisé est le prior de Jeffreys Dirichlet(½). En revanche, la carte du triangle elle-même n'est pas une construction de géométrie de l'information (Fisher–Rao ignore l'ordre des niveaux). Sur le poster : une ligne, pas un bloc.
- **Section.** [D] (justification du prior ½ et du halo), facultatif.

### 3.7 Bhatia & Davis (2000) — vérifié [Crossref]
Bhatia, R. & Davis, C. (2000). A better bound on the variance. *The American Mathematical Monthly*, 107(4), 353–357. doi:10.1080/00029890.2000.12005203
- **Apport.** Var ≤ (M − μ)(μ − m) : explique le bord supérieur parabolique du plan (position, dispersion) pour Gini/variance (rapport, corollaire 2). Utile si le poster montre le « vrai domaine » sous le triangle.
- **Section.** [A] (en légende de figure).

### 3.8 Hamilton & Ferry (2018) — vérifié [page JSS]
Hamilton, N. E. & Ferry, M. (2018). ggtern: Ternary diagrams using ggplot2. *Journal of Statistical Software, Code Snippets*, 87(3), 1–17. doi:10.18637/jss.v087.c03
- **Apport.** Référence citable pour les diagrammes ternaires (coordonnées barycentriques, lecture des trois proportions) ; je n'ai pas trouvé de référence académique sur des ternaires « rejet / adoption / débat ».
- **Section.** [F] (bonne pratique : grille, sens de lecture des axes).

---

## 4. Bayésien, rééchantillonnage, intervalles et option de rejet

### 4.1 Gelman et al. (2013), BDA3 — vérifié [Crossref]
Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A. & Rubin, D. B. (2013). *Bayesian Data Analysis* (3e éd.). Chapman & Hall/CRC. doi:10.1201/b16018
- **Apport.** Référence standard du modèle multinomial-Dirichlet conjugué : postérieur Dirichlet(n + α). C'est le moteur du halo d'incertitude et des probabilités de verdict (`ordinal/posterior.py` prévu).
- **Section.** [D].

### 4.2 Mosimann (1962) — vérifié [Crossref]
Mosimann, J. E. (1962). On the compound multinomial distribution, the multivariate β-distribution, and correlations among proportions. *Biometrika*, 49(1–2), 65–82. doi:10.1093/biomet/49.1-2.65
- **Apport.** Référence d'origine de la loi **Dirichlet-multinomiale** (multinomiale composée). À citer si le poster parle de la prédictive (« combien de votes faut-il encore pour sortir d'Incertain ? »).
- **Section.** Facultatif [D].

### 4.3 Jeffreys (1946) — vérifié [Crossref]
Jeffreys, H. (1946). An invariant form for the prior probability in estimation problems. *Proceedings of the Royal Society of London. Series A*, 186(1007), 453–461. doi:10.1098/rspa.1946.0056
- **Apport.** Prior invariant ; pour la multinomiale, il vaut Dirichlet(½, …, ½) (dérivation dans le rapport). Justifie le choix `prior = 1/2` du moteur.
- **Section.** [D].

### 4.4 Perks (1947) — vérifié [Crossref]
Perks, W. (1947). Some observations on inverse probability including a new indifference rule. *Journal of the Institute of Actuaries*, 73(2), 285–334. doi:10.1017/S0020268100012270
- **Apport.** Prior Dirichlet(1/K, …, 1/K) (« règle de Perks ») : alternative moins informative que Jeffreys quand K croît. Utile en note pour dire que le choix ½ est une décision documentée.
- **Section.** Facultatif [D].

### 4.5 Rubin (1981) — vérifié [Crossref]
Rubin, D. B. (1981). The Bayesian bootstrap. *The Annals of Statistics*, 9(1), 130–134. doi:10.1214/aos/1176345338
- **Apport.** Pont direct entre les deux camps : le bootstrap bayésien tire des poids Dirichlet(1, …, 1) sur les observations, c'est-à-dire un postérieur Dirichlet sur les catégories. Sur 5 niveaux, **bootstrap et postérieur Dirichlet donnent des halos très proches** ; le poster peut présenter l'incertitude sans en faire un débat d'écoles.
- **Section.** [D] (encadré « fréquentiste vs bayésien »).

### 4.6 Efron (1979) — vérifié [Crossref]
Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics*, 7(1), 1–26. doi:10.1214/aos/1176344552
- **Apport.** Version fréquentiste du halo (rééchantillonnage multinomial des votes). Limite à dire : à n = 15 avec des catégories vides, le bootstrap ne met jamais de masse dans une catégorie vide, contrairement au postérieur avec prior ½.
- **Section.** [D].

### 4.7 Goodman (1965) — vérifié [Crossref]
Goodman, L. A. (1965). On simultaneous confidence intervals for multinomial proportions. *Technometrics*, 7(2), 247–254. doi:10.1080/00401706.1965.10490252

### 4.8 Sison & Glaz (1995) — vérifié [Crossref]
Sison, C. P. & Glaz, J. (1995). Simultaneous confidence intervals and sample size determination for multinomial proportions. *Journal of the American Statistical Association*, 90(429), 366–369. doi:10.1080/01621459.1995.10476521
- **Apport (4.7–4.8).** Intervalles **simultanés** pour les 5 proportions : l'alternative fréquentiste au halo, et un outil de dimensionnement (« combien de votants pour un verdict stable ? »). Le rapport mesure que 16–25 % des propositions changent de régime à n = 15 contre 4–8 % à n = 200 : Sison & Glaz donne le cadre classique pour cette question de taille d'échantillon.
- **Section.** [D].

### 4.9 Chow (1970) — vérifié [Crossref]
Chow, C. K. (1970). On optimum recognition error and reject tradeoff. *IEEE Transactions on Information Theory*, 16(1), 41–46. doi:10.1109/TIT.1970.1054406
- **Apport.** **Fondement décisionnel de l'état « Incertain »** : en classification, s'abstenir quand la probabilité a posteriori de la meilleure classe est sous un seuil réalise le compromis optimal erreur / rejet. La règle de SELENE « afficher le verdict seulement si sa probabilité postérieure ≥ 0,8, sinon Incertain » est exactement une règle de Chow avec seuil 0,8 (le rapport mesure une erreur divisée par 3 à 4).
- **Section.** [D] (citation-clé du poster).
- **Contenu.** Résultat de Chow rappelé de mémoire (règle « rejeter si max_k P(k|x) < 1 − t ») ; relire l'énoncé exact avant de l'écrire en formule.

### 4.10 Herbei & Wegkamp (2006) — vérifié [Crossref]
Herbei, R. & Wegkamp, M. H. (2006). Classification with reject option. *Canadian Journal of Statistics*, 34(4), 709–721. doi:10.1002/cjs.5550340410
- **Apport.** Version statistique moderne de l'option de rejet (règle de Bayes avec coût de rejet d). Permet de dire : seuil 0,8 ⇔ coût de l'abstention fixé relativement au coût d'un mauvais verdict.
- **Section.** Facultatif [D].

---

## 5. Modèles latents ordinaux, bimodalité, identifiabilité

### 5.1 McCullagh (1980) — vérifié [Crossref]
McCullagh, P. (1980). Regression models for ordinal data. *Journal of the Royal Statistical Society: Series B*, 42(2), 109–127. doi:10.1111/j.2517-6161.1980.tb01109.x
- **Apport.** Modèles à seuils (logit / probit ordonné cumulés). Le rapport montre que, pour **une** proposition à 5 niveaux, le probit ordonné à seuils libres est saturé, et qu'un mélange de deux modes latents n'est pas identifiable (5 paramètres pour 4 ddl). Le poster peut l'énoncer comme « ce que l'histogramme ne permet pas ».
- **Section.** [E].
- **Correction.** Le rapport donne les pages 109–142 ; Crossref donne **109–127** (l'article seul ; 142 inclut probablement la discussion). Citer 109–127 ou préciser « avec discussion ».

### 5.2 Liddell & Kruschke (2018) — vérifié [Crossref]
Liddell, T. M. & Kruschke, J. K. (2018). Analyzing ordinal data with metric models: What could possibly go wrong? *Journal of Experimental Social Psychology*, 79, 328–348. doi:10.1016/j.jesp.2018.08.009
- **Apport.** Montre que traiter des réponses Likert comme métriques (moyennes, t-tests) produit des erreurs systématiques (faux positifs, inversions). Argument accessible pour un public large : pourquoi SELENE raisonne sur les cumulées et pas sur la moyenne seule.
- **Section.** [B] (motivation) ou [A].

### 5.3 Hartigan & Hartigan (1985) — vérifié [Crossref]
Hartigan, J. A. & Hartigan, P. M. (1985). The dip test of unimodality. *The Annals of Statistics*, 13(1), 70–84. doi:10.1214/aos/1176346577
- **Apport.** Test d'unimodalité de référence ; **à citer comme limite** : conçu pour des lois continues, il ne s'applique pas tel quel à 5 niveaux avec ex-æquo (`litterature.md`, § 3.3).
- **Section.** [E] (une ligne).

---

## 6. Clustering et co-clustering

### 6.1 Campello, Moulavi & Sander (2013) — vérifié [Crossref]
Campello, R. J. G. B., Moulavi, D. & Sander, J. (2013). Density-based clustering based on hierarchical density estimates. In *Advances in Knowledge Discovery and Data Mining (PAKDD 2013)*, Lecture Notes in Computer Science 7819, 160–172. Springer. doi:10.1007/978-3-642-37456-2_14
- **Apport.** Algorithme HDBSCAN. L'analyse du worker montre qu'il **ne doit pas servir de critère de verdict** : avec les réglages par défaut, il trouve ≥ 2 clusters dans 100 % des tirages sans structure, il découpe le réseau des petits n et suit les bords induits par les fibres. Résultat négatif utile.
- **Section.** [E] (encadré « pourquoi des régions fixes et pas des clusters »).
- Le numéro de volume LNCS 7819 vient de ma connaissance ; Crossref ne l'affiche pas dans la notice lue (à confirmer sur la page Springer avant impression).

### 6.2 McInnes, Healy & Astels (2017) — vérifié [Crossref]
McInnes, L., Healy, J. & Astels, S. (2017). hdbscan: Hierarchical density based clustering. *Journal of Open Source Software*, 2(11), 205. doi:10.21105/joss.00205
- **Apport.** Implémentation utilisée dans les tests. À citer avec 6.1 si l'on montre l'expérience.
- **Section.** [E].

### 6.3 Govaert & Nadif (2003) — vérifié [Crossref]
Govaert, G. & Nadif, M. (2003). Clustering with block mixture models. *Pattern Recognition*, 36(2), 463–473. doi:10.1016/S0031-3203(02)00074-2

### 6.4 Govaert & Nadif (2013) — vérifié [Crossref]
Govaert, G. & Nadif, M. (2013). *Co-Clustering: Models, Algorithms and Applications*. Wiley-ISTE. doi:10.1002/9781118649480
- **Apport (6.3–6.4).** Modèle à blocs latents : c'est le moteur `coclustering.single` existant de civiqhub-selene. Rôle sur ce poster : **couche seconde** qui décompose un « To debate » en groupes de votants (« Adopter » dans un groupe, « Rejeter » dans l'autre), ce que l'histogramme seul ne peut pas identifier.
- **Section.** [E] (perspective).

### 6.5 Jacques & Biernacki (2018) — vérifié [Crossref]
Jacques, J. & Biernacki, C. (2018). Model-based co-clustering for ordinal data. *Computational Statistics & Data Analysis*, 123, 101–115. doi:10.1016/j.csda.2018.01.014
- **Apport.** Co-clustering **spécifiquement ordinal** (modèle BOS). Plus proche de données Likert que le modèle à blocs gaussien ; à citer si le poster évoque la décomposition par groupes.
- **Section.** Facultatif [E].

### 6.6 Corneli, Bouveyron & Latouche (2020) — vérifié [Crossref]
Corneli, M., Bouveyron, C. & Latouche, P. (2020). Co-clustering of ordinal data via latent continuous random variables and not missing at random entries. *Journal of Computational and Graphical Statistics*, 29(4), 771–785. doi:10.1080/10618600.2020.1739533
- **Apport.** Co-clustering ordinal avec valeurs manquantes non aléatoires (un votant ne vote pas sur tout). Déjà dans l'ancien poster ; pages ajoutées.
- **Section.** Facultatif [E].

### 6.7 Références de l'ancien poster — toutes vérifiées [Crossref, JMLR]
- Daudin, J.-J., Picard, F. & Robin, S. (2008). A mixture model for random graphs. *Statistics and Computing*, 18(2), 173–183. doi:10.1007/s11222-007-9046-7 (Crossref date la mise en ligne de 2007 ; volume imprimé 2008).
- Airoldi, E. M., Blei, D. M., Fienberg, S. E. & Xing, E. P. (2008). Mixed membership stochastic blockmodels. *Journal of Machine Learning Research*, 9, 1981–2014.
- Biernacki, C., Celeux, G. & Govaert, G. (2000). Assessing a mixture model for clustering with the integrated completed likelihood. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 22(7), 719–725. doi:10.1109/34.865189
- Rohe, K., Qin, T. & Yu, B. (2016). Co-clustering directed graphs to discover asymmetries and directional communities. *PNAS*, 113(45), 12679–12684. doi:10.1073/pnas.1525793113
- **Apport.** Elles portaient le poster co-clustering. Pour le triangle, seules Govaert & Nadif (et éventuellement ICL de Biernacki et al. pour le choix du nombre de groupes) restent pertinentes ; les modèles de graphes (Daudin, Airoldi, Rohe) sont **hors sujet** ici.
- Les références de `c5_references.tex` sont exactes ; il manquait seulement les pages (ajoutées ci-dessus).

---

## 7. Dataviz et design pour la décision

### 7.1 Munzner (2014) — vérifié [Crossref]
Munzner, T. (2014). *Visualization Analysis and Design*. A K Peters/CRC Press. doi:10.1201/b17511
- **Apport.** Cadre « what / why / how » et hiérarchie des canaux : la **position sur une échelle commune** est le canal le plus précis, ce qui justifie de coder le verdict par la position dans le triangle et non par la couleur seule.
- **Section.** [F].

### 7.2 Cleveland & McGill (1984) — vérifié [Crossref]
Cleveland, W. S. & McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association*, 79(387), 531–554. doi:10.1080/01621459.1984.10478080
- **Apport.** Expériences fondatrices sur la précision des tâches perceptives (position > longueur > angle > aire > couleur). Argument pour garder les **barres divergentes** comme « vue de vérité » à côté du triangle.
- **Section.** [F].

### 7.3 Heiberger & Robbins (2014) — vérifié [Crossref]
Heiberger, R. M. & Robbins, N. B. (2014). Design of diverging stacked bar charts for Likert scales and other applications. *Journal of Statistical Software*, 57(5), 1–32. doi:10.18637/jss.v057.i05
- **Apport.** Standard de visualisation des réponses Likert (barres empilées divergentes centrées sur le neutre). C'est la vue de détail de chaque proposition dans DANDELION/SELENE.
- **Section.** [F].
- Les pages 1–32 viennent de ma connaissance ; Crossref ne les affiche pas.

### 7.4 Padilla, Kay & Hullman (2021) — vérifié [Crossref]
Padilla, L., Kay, M. & Hullman, J. (2021). Uncertainty visualization. In *Wiley StatsRef: Statistics Reference Online*, 1–18. doi:10.1002/9781118445112.stat08296
- **Apport.** Synthèse récente sur la visualisation de l'incertitude (fréquences, ensembles, halos). Référence générale du bloc incertitude.
- **Section.** [D] / [F].
- **Correction.** La demande la datait de 2022 ; Crossref donne **2021** (mise en ligne).

### 7.5 Kay, Kola, Hullman & Munson (2016) — vérifié [Crossref]
Kay, M., Kola, T., Hullman, J. R. & Munson, S. A. (2016). When (ish) is my bus? User-centered visualizations of uncertainty in everyday, mobile predictive systems. In *Proceedings of CHI 2016*, 5092–5103. ACM. doi:10.1145/2858036.2858558

### 7.6 Fernandes, Walls, Munson, Hullman & Kay (2018) — vérifié [page du laboratoire, DOI]
Fernandes, M., Walls, L., Munson, S., Hullman, J. & Kay, M. (2018). Uncertainty displays using quantile dotplots or CDFs improve transit decision-making. In *Proceedings of CHI 2018*. ACM. doi:10.1145/3173574.3173718
- **Apport (7.5–7.6).** Les **affichages en fréquences discrètes** (quantile dotplots, 50 issues) mènent à de meilleures décisions que l'absence d'incertitude ou le texte. Justifie le choix de montrer l'incertitude par un **nuage de tirages postérieurs** (`samples`, ≤ 48 points) plutôt qu'une ellipse.
- **Section.** [D] / [F].

### 7.7 Hullman, Resnick & Adar (2015) — vérifié [Crossref]
Hullman, J., Resnick, P. & Adar, E. (2015). Hypothetical outcome plots outperform error bars and violin plots for inferences about reliability of variable ordering. *PLOS ONE*, 10(11), e0142444. doi:10.1371/journal.pone.0142444
- **Apport.** Les « HOPs » (animation de tirages) aident à juger la fiabilité d'un **ordre** : directement applicable à l'animation des tirages Dirichlet d'une proposition qui hésite entre deux sommets.
- **Section.** [F] (idée d'interaction).

### 7.8 Hullman (2020) — vérifié [Crossref]
Hullman, J. (2020). Why authors don't visualize uncertainty. *IEEE Transactions on Visualization and Computer Graphics*, 26(1), 130–139. doi:10.1109/TVCG.2019.2934287
- **Apport.** Les auteurs omettent l'incertitude par crainte de brouiller le message. Justifie de faire de l'incertitude un **état produit explicite** (« Incertain ») plutôt qu'un détail graphique.
- **Section.** [D] / [F].

### 7.9 Correll, Moritz & Heer (2018) — vérifié [Crossref]
Correll, M., Moritz, D. & Heer, J. (2018). Value-suppressing uncertainty palettes. In *Proceedings of CHI 2018*, 1–11. ACM. doi:10.1145/3173574.3174216
- **Apport.** Palettes qui **fusionnent** les valeurs quand l'incertitude est forte : traduction graphique exacte de l'état « Incertain » (la couleur du verdict se désature vers un gris commun quand la probabilité postérieure baisse).
- **Section.** [F] (choix de couleur).

---

## 8. Auto-configuration des seuils (plus grand trou)

### 8.1 Fisher (1958) — vérifié [Crossref]
Fisher, W. D. (1958). On grouping for maximum homogeneity. *Journal of the American Statistical Association*, 53(284), 789–798. doi:10.1080/01621459.1958.10501479
- **Apport.** Partition optimale d'une variable 1-D en classes homogènes (programmation dynamique) ; base des « ruptures naturelles ». Lien avec l'auto-configuration de τ, δ : chercher le plus grand trou revient à une partition 1-D en deux classes. **Lien correct mais modeste.**
- **Section.** [G] (note).

### 8.2 Otsu (1979) — vérifié [Crossref]
Otsu, N. (1979). A threshold selection method from gray-level histograms. *IEEE Transactions on Systems, Man, and Cybernetics*, 9(1), 62–66. doi:10.1109/TSMC.1979.4310076
- **Apport.** Seuil maximisant la variance inter-classes d'un histogramme 1-D. Alternative standard au « plus grand trou », plus robuste quand le trou est mal défini. À citer si l'on compare les deux.
- **Section.** [G].

### 8.3 Jenks (1967) — non vérifié
Jenks, G. F. (1967). The data model concept in statistical mapping. *International Yearbook of Cartography*, 7, 186–190.
- Titre et revue retrouvés sur des pages secondaires ; **volume et pages non confirmés** par une source primaire dans cette session. **Ne pas citer** ; Fisher (1958) suffit.

---

## 9. Références de `litterature.md` et du rapport non revérifiées dans cette session

Ces références ont été vérifiées par la revue précédente (`litterature.md`, `rapport.md`), mais pas pendant cette session ; selon la règle, elles ne sont **pas proposées** pour le poster tant qu'elles ne sont pas revérifiées :
- Leti (1983), *Statistica descrittiva* : ouvrage jamais consulté (formule vue dans `wINEQ`).
- Gini (1912) ; Ceriani & Verme (2024) ; Simpson (1949) : hors sujet pour le poster (Gini–Simpson est nominal).
- Capecchi & Iannario (2016) ; Gadrich, Bashkansky & Zitikis (2015) ; Giudici & Raffinetti (2011) ; Kobus & Miłoś (2012) ; Kobus (2015) ; Lv, Wang & Xu (2015) ; Reardon (2009) : lien secondaire.
- Mouw & Sobel (2001) : volume et pages marqués [F] dans `litterature.md`.
- Wolfson (1994) : conçu pour des revenus continus.
- Modèles CUB (Piccolo 2003 ; D'Elia & Piccolo 2005 ; Iannario 2010, 2012 ; Piccolo & Simone 2019) : unimodaux par construction, hors du propos du poster.
- Teicher (1963) : **partiellement vérifiée** dans le rapport (numéro et pages non confirmés).
- Amari & Nagaoka (2000) ; Miyamoto et al. (arXiv:2304.14885) : à revérifier ; Amari (2016) les remplace pour une ligne.
- Claveria (2018, arXiv) : prépublication, formule non vérifiée.
- Talk to the City : page de projet, pas de publication.

---

## 10. Corrections apportées à `litterature.md` et au rapport

1. **Leik (1966)** : DOI 10.2307/1388242 ajouté. La notice n'était vérifiée que par la bibliographie d'`agrmt` ; elle l'est maintenant par Crossref.
2. **Vallander (1973)** (rapport) : l'orthographe Crossref est **Vallender**, et la traduction anglaise date de **1974** (18(4), 784–786).
3. **McCullagh (1980)** (rapport) : pages **109–127** selon Crossref, et non 109–142 (la différence correspond sans doute à la discussion).
4. **Polis (Small et al. 2021)** : notice correcte (5 auteurs, 26(2), 1–26) ; la notice Crossref est incomplète (un seul auteur, titre espagnol) : ne pas importer la notice Crossref telle quelle dans un gestionnaire de références.
5. **Allison & Foster (2004)**, **Tastle & Wierman (2007)**, **Esteban & Ray (1994)** : DOI absents de `litterature.md` ; ajoutés.
6. **DiMaggio et al. (1996)** : la notice Crossref porte la coquille « American's ».
7. Pour la demande elle-même : **Bosch** = 2006, « Characterizations **on** … » (et non 2005, « of ») ; **Padilla, Kay & Hullman** = 2021 (et non 2022).
8. Aucune référence **inexistante** n'a été trouvée dans `litterature.md` ; ses notices marquées [V] sont confirmées par Crossref pour toutes celles revérifiées ici (Leik, Tastle–Wierman, van der Eijk, Blair–Lacy, Berry–Mielke, Kvålseth, Esteban–Ray, Duclos–Esteban–Ray, Allison–Foster, Abul Naga–Yalcin, Apouey, Koudenburg et al., DiMaggio et al., Pfister et al., Hartigan & Hartigan, Heiberger & Robbins, Polis, Wojcik et al., Ovadya & Thorburn, Small et al. 2023). Les **contenus** marqués [F] (formule P₂ d'Apouey, ordre d'Allison–Foster, dénominateur du BC) restent à relire dans le texte.

---

## Recommandation

### Liste resserrée pour le poster (22 références, toutes vérifiées)

**[A] Problème et géométrie du triangle**
1. Vallender (1974) — W1 en 1-D = ℓ1 des cumulées ; fonde la carte des cumulées et « Leik = transport à l'unanimité ».
2. Peyré & Cuturi (2019) — référence générale du transport optimal.
3. Aitchison (1982) — la géométrie compositionnelle, écartée (catégories vides à l'infini, ordre ignoré).
4. Bhatia & Davis (2000) — bord parabolique du domaine réel (en légende de figure).

**[B] Les axes : mesures ordinales**
5. Leik (1966) — axe de dissensus du triangle.
6. Blair & Lacy (2000) — Gini ordinal (= l² = IOV).
7. van der Eijk (2001) — agrément A, pour lever l'ambiguïté du sommet « débat ».
8. Tastle & Wierman (2007) — mesure de consensus de référence, pour la comparaison.
9. Esteban & Ray (1994) — dispersion ≠ polarisation.
10. Allison & Foster (2004) — position et dispersion autour de la médiane, sans codage cardinal.
11. Liddell & Kruschke (2018) — pourquoi ne pas traiter Likert comme métrique.

**[C] Choix social et délibération**
12. Balinski & Laraki (2007) — jugement majoritaire : agrégation médiane de mentions ordinales.
13. Small et al. (2021) — Polis, consensus informé par les groupes.
14. Wojcik et al. (2022) — bridging-based ranking (Community Notes).
15. Dryzek & List (2003) — articuler agrégation et délibération (« To debate » renvoie à la délibération).

**[D] Incertitude et état « Incertain »**
16. Gelman et al. (2013) — postérieur Dirichlet-multinomial.
17. Jeffreys (1946) — prior Dirichlet(½).
18. Rubin (1981) — bootstrap bayésien = pont fréquentiste / bayésien.
19. Chow (1970) — option de rejet : fondement de « Incertain » (seuil 0,8).
20. Sison & Glaz (1995) — intervalles simultanés et taille d'échantillon.

**[E] Ce que la carte ne voit pas / [F] Dataviz**
21. Campello, Moulavi & Sander (2013) — HDBSCAN, résultat négatif (pas de clusters comme verdicts).
22. Correll, Moritz & Heer (2018) — palettes qui suppriment la valeur sous incertitude.

Remplaçants si la place le permet ou si un bloc change : Heiberger & Robbins (2014) (barres divergentes), Fernandes et al. (2018) (dotplots de tirages), Hullman (2020), Govaert & Nadif (2013) (co-clustering en perspective), McCullagh (1980) (modèle à seuils non identifiable), Apouey (2007) (famille unifiant Leik et Gini, formule à relire), Koudenburg et al. (2021), Munzner (2014), Fisher (1958) (seuils).

### À ne pas citer

| Référence | Raison |
|---|---|
| Jenks (1967) | Non vérifié (volume et pages non confirmés). Fisher (1958) couvre le besoin. |
| Leti (1983) | Ouvrage jamais consulté ; citer Blair & Lacy pour la même mesure. |
| Bosch (2006, thèse) | Vérifié, mais littérature grise ; citer Alcalde-Unzu & Vorsatz (2013). |
| Saari (1995) | Vérifié, mais lien lâche (triangle de classements de 3 candidats, pas de jugements). |
| Amari (2016), géométrie de l'information | Vérifié, mais lien secondaire : Fisher–Rao ignore l'ordre ; n'en garder qu'une ligne sur le prior de Jeffreys, sans en faire un pilier. |
| Daudin et al. (2008), Airoldi et al. (2008), Rohe et al. (2016) | Vérifiés, mais propres au poster co-clustering (graphes) : hors sujet ici. |
| Hartigan & Hartigan (1985), Pfister et al. (2013) | Vérifiés, mais seulement comme contre-exemples ; à citer uniquement si le poster montre l'échec des tests de bimodalité. |
| Duclos, Esteban & Ray (2004) | Vérifié ; version continue, peu utile à 5 niveaux. |
| Kvålseth (1995), Berry & Mielke (1992) | Vérifiés, redondants avec Blair & Lacy. |
| Alcalde-Unzu & Vorsatz (2013), García-Lapresta & Pérez-Román (2011), Hashemi & Endriss (2014) | Vérifiés, mais portent sur des préférences (classements), pas des jugements Likert ; une seule suffit si le relecteur COMSOC l'attend. |
| Tessler et al. (2024), Small et al. (2023), Hsiao et al. (2018) | Vérifiés ; contexte d'actualité, pas de lien méthodologique. |
| Modèles CUB, Mouw & Sobel, Teicher, Claveria, Talk to the City | Non revérifiés dans cette session (§ 9). |
| Gini (1912), Simpson (1949), Reynal-Querol | Mesures nominales, à proscrire pour l'axe de dissensus. |
