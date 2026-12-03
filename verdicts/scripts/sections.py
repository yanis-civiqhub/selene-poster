"""Rangées du poster (HTML + MathML). Construit par build_poster.py."""
import sys
sys.dont_write_bytecode = True
import numpy as np
import geom as G
import figures_poster as FP
import hero_svg
from mml import M, e, frac, frK, sub, sup, row, mo, mi, mt, Sum, Min, under, sp, uo, SUM

P_ = FP.synth_props()
TAU, DELTA, _W, _wd, _e, _g, _f, _el, CLS = FP.thresholds(P_)
COUNTS = {k: int((CLS == k).sum()) for k in ("debate", "adopt", "reject", "indifferent")}
fr = FP.fr

Fc = sub(e("F"), e("c"))
oneF = e("1 −") + Fc
DL = sub(e("d"), e("L"))
pk = sub(e("p"), e("k"))
WD, WA, WR = sub(e("w"), e("D")), sub(e("w"), e("A")), sub(e("w"), e("R"))
ELL, UU = sub(e("ℓ"), e("m")), sub(e("u"), e("m"))
dprime = e("d ′")


def tag(kind, txt):
    return f'<span class="b {kind}">{txt}</span>'


def blk(num, title, body, cls="", style=""):
    return (f'<section class="blk {cls}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}>\n'
            f'  <h2><span class="n">{num}</span> {title}</h2>\n  <div class="bd">\n{body}\n  </div>\n</section>')


# ------------------------------------------------------------------ bloc 1
def bloc1():
    DK = sub(e("Δ"), e("K − 1"))
    Ep = sub(e("𝔼"), e("p"))
    t_def = M(e("t ( p ) ="), frK("1"), Sum("k = 1", "K"), e("( k − 1 )"), pk, e("="), frac(row(Ep, e("[ X ] − 1")), e("K − 1")), block=True)
    d_def = M(sub(e("d"), e("m")), e("( p ) ∈ [ 0 , 1 ] ,"), sp(), e("m ∈ { L , G , TW , vdE } ,"), sp("1em"),
              sub(e("d"), e("m")), e("( δ_j ) = 0 ,"), sp(), sub(e("d"), e("m")), e("("), frac(e("1"), e("2")), e("δ_1 +"),
              frac(e("1"), e("2")), e("δ_K ) = 1"), block=True)
    cost = M(e("c ( i , j ) = | i − j |"))
    W = M(sub(e("W"), e("c")), e("( p , q ) ="), Min("π ∈ Π ( p , q )"), Sum("i , j"), sub(e("π"), e("ij")), e("c ( i , j ) ="),
          Sum("c = 1", "K − 1"), e("|"), Fc, e("( p ) −"), Fc, e("( q ) |"), block=True)
    leik = M(DL, e("( p ) ="), frK("2"), Min("j ∈ ⟦ 1 , K ⟧"), sub(e("W"), e("c")), e("( p , δ_j ) ="), frK("2"),
             Sum("c = 1", "K − 1"), e("min ("), Fc, e(","), oneF, e(")"), block=True)
    arg = M(under(e("argmin"), e("j")), sub(e("W"), e("c")), e("( p , δ_j ) = med ( p )"))
    ex = M(sub(e("W"), e("c")), e("( p , δ_4 ) = 0,10 + 0,30 + 0,45 + 0,25 = 1,10"), sp("1em"), e("⇒"), sp("1em"),
           DL, e("="), frac(e("1"), e("2")), e("· 1,10 = 0,55 ,"), sp("1em"), e("t ="), frac(e("3,4 − 1"), e("4")), e("= 0,60"))
    gini = M(sub(e("d"), e("G")), e("( p ) ="), frK("2"), sub(e("𝔼"), e("j ∼ p")), sub(e("W"), e("c")), e("( p , δ_j ) ="),
             frK("4"), Sum("c"), Fc, e("("), oneF, e(")"))
    clog = M(sub(e("c"), e("log")), e("( i , y ) = −"), sub(e("log"), e("2")), e("("), e("1 −"), frac(e("| i − y |"), e("K − 1")), e(")"))
    tw = M(sub(e("d"), e("TW")), e("( p ) ="), sub(e("W"), sub(e("c"), e("log"))), e("( p , δ_μ ) ,"), sp(), e("μ ="), Ep, e("[ X ]"))
    vde = M(sub(e("d"), e("vdE")), e("( p ) ="), frac(e("1 − A ( p )"), e("2")), e(","), sp(), e("p ="), Sum("ℓ"), e("w_ℓ"),
            sub(e("𝒰"), sub(e("S"), e("ℓ"))), e(","), sp(), e("A ( p ) ="), Sum("ℓ"), e("w_ℓ A ( S_ℓ )"))
    return f'''    <div class="two">
      <div>
        <p class="md"><b>Le repère.</b> Un histogramme {M(e("p ∈"), DK)} devient un point du plan :</p>
        <div class="eqb">{M(sub(e("Φ"), e("m")), e(":"), DK, e("→"), sup(e("[ 0 , 1 ]"), e("2")), e(","), sp(), e("p ↦ ( t ( p ) , d_m ( p ) )"), block=True)}</div>
        <p class="md"><b>Position = vote moyen</b>, ramené à [0, 1].</p>
        <div class="eqb">{t_def}</div>
        <p class="md"><b>Dissensus = une mesure au choix</b> (bloc 2) :</p>
        <div class="eqb">{d_def}</div>
      </div>
      <div>
        <p class="md"><b>Leik = coût du transport optimal vers le consensus le plus proche.</b> La fonction de coût {cost} pénalise le déplacement d’un vote du niveau {M(e("i"))} au niveau {M(e("j"))} : un cran coûte 1 (norme L¹).</p>
        <div class="eqb">{W}</div>
        <div class="eqb hl">{leik}</div>
        <p class="sm">Le consensus le plus proche est la médiane, {arg} ; égalité de droite : Vallender (1974). {tag("dem", "démontré")}</p>
      </div>
    </div>
    <figure><img src="figures/p1_transport.png" alt="Cinq étapes du transport optimal de l’histogramme (10, 20, 15, 30, 25) vers l’unanimité au niveau 4, la médiane : coût cumulé 0,10 ; 0,40 ; 0,85 ; 1,10"></figure>
    <div class="eqb c">{ex}</div>
    <table class="fm">
      <caption><b>Les autres mesures dans le même langage</b></caption>
      <tr><td><b>Gini</b></td><td>{gini}</td><td>consensus tiré au hasard parmi les votants, au lieu du plus proche {tag("dem", "démontré")}</td></tr>
      <tr><td><b>Tastle–Wierman</b></td><td>{tw}, {clog}</td><td>consensus au vote moyen μ, coût logarithmique</td></tr>
      <tr><td><b>van der Eijk</b></td><td>{vde}</td><td>pas un transport : couches uniformes {M(e("𝒰 ( S_ℓ )"))}, {M(e("A ( S )"))} = unimodalité de la couche</td></tr>
    </table>'''


# ------------------------------------------------------------------ bloc 2
def bloc2():
    return '''    <figure><img src="figures/p2_familles.png" alt="Trois familles d’histogrammes : minorité à l’autre extrême, minorité voisine, deux camps qui s’écartent ; valeurs de Leik, Gini, Tastle–Wierman et van der Eijk"></figure>
    <p class="sm">① Une minorité lointaine : Tastle–Wierman et Gini l’amplifient, Leik et van der Eijk la comptent linéairement (2ε). ② Une minorité voisine : Gini la voit, van der Eijk presque pas. ③ Un trou entre deux camps : seul van der Eijk divise par deux le cas sans trou.</p>
    <table class="cmp xs">
      <thead><tr><th>Mesure</th><th>ce qu’elle mesure</th><th>réagit à</th><th>aveugle à</th></tr></thead>
      <tbody>
        <tr class="sel"><td><b>Leik</b> (défaut)</td><td>crans jusqu’à la médiane</td><td>la minorité, linéairement</td><td>l’au-delà de la médiane</td></tr>
        <tr><td><b>Gini</b></td><td>écart entre deux votants</td><td>petites minorités, amplifiées</td><td>40/60 contre 50/50</td></tr>
        <tr><td><b>Tastle–Wierman</b></td><td>écart de chacun à la moyenne</td><td>voix très éloignées</td><td>les camps</td></tr>
        <tr><td><b>van der Eijk</b></td><td>trous dans l’histogramme</td><td>blocs séparés</td><td>la taille des blocs</td></tr>
      </tbody>
    </table>'''


# ------------------------------------------------------------------ bloc 3
def bloc3():
    rows = [("Leik", "lecture simple (crans jusqu’au consensus le plus proche), linéaire, robuste", "on veut amplifier les petites minorités lointaines"),
            ("Gini", "repérer tôt une petite minorité, même voisine (pente double de celle de Leik)", "il faut distinguer 40/60 de 50/50 : Gini sature"),
            ("Tastle–Wierman", "punir fort les voix très éloignées de l’avis moyen", "le vote est structuré en camps : la référence est une moyenne fictive"),
            ("van der Eijk", "détecter une opinion coupée en blocs (polarisation)", "une minorité sans trou doit compter : deux voisins 50/50 valent 0,125")]
    tr = "\n".join(f'        <tr{" class=sel" if i == 0 else ""}><td><b>{a}</b></td><td><span class="ok"></span>{b}</td><td><span class="ko"></span>{c}</td></tr>'
                   for i, (a, b, c) in enumerate(rows))
    gl = M(sub(e("d"), e("G")), e("≥"), DL) + " car " + M(e("4 F ( 1 − F ) ≥ 2 min ( F , 1 − F )"))
    return f'''    <table class="cmp why md">
      <thead><tr><th></th><th>la choisir pour</th><th>l’éviter si</th></tr></thead>
      <tbody>
{tr}
      </tbody>
    </table>
    <p class="md">Pour tout histogramme, {gl} ; égalité si chaque {M(Fc)} vaut 0, ½ ou 1. {tag("dem", "démontré")}</p>
    <p class="md">Un même histogramme n’a pas le même {M(e("d"))} selon la mesure : les seuils se règlent après le redressement (bloc 5), qui ramène toutes les mesures dans le même triangle.</p>'''


# ------------------------------------------------------------------ bloc 4
def bloc4():
    return '''    <figure><img src="figures/p3_domaines.png" alt="Quatre histogrammes de référence, dont une unanimité, placés dans le domaine (t, d) de chaque mesure : Leik triangle à encoches de un quart, Gini cloche 4t(1−t), Tastle–Wierman cloche d’entropie, van der Eijk triangle à encoches de un huitième"></figure>
    <p class="xs mute">Trait plein : borne démontrée. Pointillé : borne calculée sur les 135 751 histogrammes de la grille au pas de 1/40, non démontrée. Dans les deux cas la borne est atteinte : le domaine est fermé.</p>'''


# ------------------------------------------------------------------ bloc 5
def bloc5():
    span = frac(row(e("d −"), ELL, e("( t )")), row(UU, e("( t ) −"), ELL, e("( t )")))
    tr = M(dprime, e("= 2 min ( t , 1 − t ) ·"), span, block=True)
    w = M(e("( w_R , w_D , w_A ) = ( 1 − t −"), frac(dprime, e("2")), e(", "), dprime, e(", t −"), frac(dprime, e("2")), e(")"), block=True)
    x = M(e("x = ( K − 1 ) t − ⌊ ( K − 1 ) t ⌋"))
    rows = [("Leik", e("2 min ( t , 1 − t )"), row(frK("2"), e("min ( x , 1 − x )"))),
            ("Gini", e("4 t ( 1 − t )"), row(frK("4"), e("x ( 1 − x )"))),
            ("T–W", e("H_2 ( t )"), mi("h") + e("( x )") + mt(" (deux voisins)")),
            ("vdE", e("2 min ( t , 1 − t )"), mt("numérique"))]
    tb = "\n".join(f"        <tr><td><b>{a}</b></td><td>{M(b)}</td><td>{M(c)}</td></tr>" for a, b, c in rows)
    return f'''    <p class="sm">Purement graphique : on étire verticalement le domaine {M(e("ℓ_m ( t ) ≤ d ≤ u_m ( t )"))} (bloc 4) pour que les points recouvrent tout le triangle.</p>
    <div class="eqb">{tr}</div>
    <div class="eqb">{w}</div>
    <table class="fm sm">
      <tr><th></th><th>{M(UU, e("( t )"))}</th><th>{M(ELL, e("( t )"))}, {x}</th></tr>
{tb}
    </table>
    <p class="sm">{M(e("t"))} inchangé, {M(e("d ↦"), dprime)} croissante à {M(e("t"))} fixé ({M(dprime, e("= 0"))} si {M(UU, e("="), ELL)}) : l’ordre des propositions ne change pas.</p>
    <figure><img src="figures/p5_ecrans.png" alt="Les quatre écrans après redressement : nuages gris qui couvrent le triangle et les quatre histogrammes de référence"></figure>'''


# ------------------------------------------------------------------ bloc 6
def bloc6():
    return f'''    {hero_svg.build()}'''


# ------------------------------------------------------------------ bloc 7
def bloc7():
    tau = M(e("τ ="), sub(e("w"), row(e("D ,"), e("( N_D )"))))
    delta = M(e("δ ="), sub(e("e"), e("( N_A )")), sp(".35em"), mt("sur"), sp(".35em"), e("{ w_D < τ , g ≤ α }"))
    g = M(e("g = p_1 + p_2 ,"), sp(), e("f = p_4 + p_5 ,"), sp(), e("e = w_A − w_R"))
    rule = M(e("classe ( p ) ="), "<mrow><mo>{</mo><mtable columnalign=\"left left\">"
             f"<mtr><mtd>{e('#Débattre')}</mtd><mtd>{e('w_D ≥ τ')}</mtd></mtr>"
             f"<mtr><mtd>{e('#Adopter')}</mtd><mtd>{e('e ≥ δ , g ≤ α')}</mtd></mtr>"
             f"<mtr><mtd>{e('#Rejeter')}</mtd><mtd>{e('e ≤ − δ , f ≤ α')}</mtd></mtr>"
             f"<mtr><mtd>{e('#Indifférent')}</mtd><mtd>{mt('sinon')}</mtd></mtr></mtable></mrow>", block=True)
    return f'''    <ul class="pl sm">
      <li><b>{M(e("N_D"))} débats</b> possibles dans le temps imparti → {tau}, le {M(e("N_D"))}-ième plus grand {M(WD)}.</li>
      <li><b>α</b> : part maximale d’insatisfaits acceptée, avec {g}.</li>
      <li><b>{M(e("N_A"))} propositions</b> applicables → {delta}.</li>
    </ul>
    <div class="eqb">{rule}</div>
    <figure><img src="figures/p7_seuils.png" alt="Sur 60 propositions synthétiques : budget de 8 débats donnant tau = 0,77, budget de 12 adoptions parmi les éligibles donnant delta = 0,55"></figure>
    <p class="sm">60 propositions synthétiques, {M(e("N_D = 8 , N_A = 12 , α = 0,25"))} : {COUNTS["debate"]} débats, {COUNTS["adopt"]} adoptions, {COUNTS["reject"]} rejets, {COUNTS["indifferent"]} indifférents. Variantes : {M(e("N_D = ⌊ T / θ ⌋"))} (séance T, débat θ) ; budget B : max {M(e("∑ e_i"))} sous {M(e("∑ c_i ≤ B"))}.</p>'''


# ------------------------------------------------------------------ bloc 8
def bloc8():
    p = np.array([38, 8, 4, 10, 40]) / 100
    t = float(G.tmean(p[None])[0]); d = float(G.leik_d(p[None])[0]); lo, up = (float(v) for v in G.bounds("leik", t))
    w = G.to_screen(t, d, "leik")
    steps = [("Entrée", M(e("n = ( n_1 , … , n_K )")) + ", mesure m, budgets " + M(e("( N_D , N_A , α )")), "n = (156, 33, 16, 41, 166)"),
             ("Proportions", M(e("p_k = n_k /"), Sum("k"), e("n_k ,"), sp(), Fc, e("="), Sum("k ≤ c"), pk), "p = (0,38 ; 0,08 ; 0,04 ; 0,10 ; 0,40)"),
             ("Placer le point", M(e("t ="), frK("1"), Sum("k"), e("( k − 1 )"), pk, e(", d = d_m ( p )")), f"t = {fr(t, 3)}, d = {fr(d)}"),
             ("Transformer", M(dprime, e("= 2 min ( t , 1 − t )"), frac(row(e("d −"), ELL), row(UU, e("−"), ELL)), e(", w")),
              f"d′ = 0,97 × 0,84 / 0,94 = {fr(w[1])}"),
             ("Seuils", M(e("τ , δ")) + " depuis " + M(e("( N_D , N_A , α )")) + " sur toutes les propositions", f"τ = {fr(TAU)}, δ = {fr(DELTA)}"),
             ("Classe", M(WD, e("≥ τ → #Débattre ; e ≥ δ , g ≤ α → #Adopter ; e ≤ − δ , f ≤ α → #Rejeter")), f"w_D = {fr(w[1])} ≥ τ → Débattre")]
    li = "\n".join(f'      <div class="st"><i>{i + 1}</i><div><b>{a}</b><div class="f">{b}</div><div class="exv">{c}</div></div></div>'
                   for i, (a, b, c) in enumerate(steps))
    assert w[1] >= TAU
    return f'''    <div class="pipe">
{li}
    </div>
    <p class="xs mute">En gris : la proposition n° 17 du bloc 6.</p>
    <p class="joke">Lemme du perroquet mort (Bonisseur de La Bath, 1955, non publié). Toute variété de Likert munie d’une connexion de Lévi-Civita à l’apéritif admet un filtre de Kalman dont le noyau, convolé par une loi de Dirichlet suffisamment vexée, converge presque sûrement vers un consensus stable au sens de Lyapunov, sauf le mardi. Démonstration : triviale, pour qui a le bon goût de ne pas la demander.</p>'''


def rows():
    return f'''<!-- ============================ RANGÉE 1 ============================ -->
<div class="row">
{blk(1, "Le repère : position et dissensus", bloc1(), "s2")}
{blk(2, "Quatre mesures, trois familles qui les séparent", bloc2())}
{blk(3, "Quelle mesure, pourquoi", bloc3())}
</div>

<!-- ============================ RANGÉE 2 ============================ -->
<div class="row">
{blk(4, "Quatre histogrammes, quatre mesures, quatre formes", bloc4(), "s2")}
{blk(5, "Redresser chaque domaine en triangle", bloc5())}
{blk(6, "Le triangle des verdicts", bloc6(), "hero")}
</div>

<!-- ============================ RANGÉE 3 ============================ -->
<div class="row">
{blk(7, "Régler les seuils par des budgets", bloc7())}
{blk(8, "L’algorithme, de l’histogramme à la classe", bloc8())}
{blk(9, "À venir", '    <p class="md mute">Bloc réservé.</p>', "s2 empty")}
</div>
'''
