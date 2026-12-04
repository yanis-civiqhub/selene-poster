"""Rangées du poster (HTML + MathML). Construit par build_poster.py."""
import sys
sys.dont_write_bytecode = True
import numpy as np
import geom as G
import figures_poster as FP
import hero_svg
import mcp_svg
from mml import M, e, frac, frK, sub, sup, subsup, row, mo, mi, mt, Sum, Min, under, sp, uo, SUM

P_ = FP.synth_props()
T_ = FP.radii(P_)                      # deux rayons depuis les budgets (N_D, N_A, α)
R_D, R_C, COUNTS = T_.r_d, T_.r_c, T_.counts
assert T_.disjoint and COUNTS["debate"] == FP.ND and COUNTS["adopt"] == FP.NA and not T_.capped, (R_D, R_C, COUNTS)
fr = FP.fr

Fc = sub(e("F"), e("c"))
oneF = e("1 −") + Fc
DL = sub(e("d"), e("L"))
pk = sub(e("p"), e("k"))
WD, WA, WR = sub(e("w"), e("D")), sub(e("w"), e("A")), sub(e("w"), e("R"))
VERDICT = {"debate": "To debate", "adopt": "To adopt", "reject": "To reject", "uncertain": "Uncertain"}   # noms de l'interface (selene-web)
RD, RC = sub(e("r"), e("D")), sub(e("r"), e("C"))


def rho(k, sq=False):
    return subsup(e("ρ"), e(k), e("2")) if sq else sub(e("ρ"), e(k))


def vname(k):
    return mi(VERDICT[k].replace(" ", "\u00a0"), "normal")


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
    <table class="fm">
      <caption><b>Les autres mesures dans le même langage</b></caption>
      <tr><td><b>Gini</b></td><td>{gini}</td><td>consensus tiré au hasard parmi les votants, au lieu du plus proche {tag("dem", "démontré")}</td></tr>
      <tr><td><b>Tastle–Wierman</b></td><td>{tw}, {clog}</td><td>consensus au vote moyen μ, coût logarithmique</td></tr>
      <tr><td><b>van der Eijk</b></td><td>{vde}</td><td>pas un transport : couches uniformes {M(e("𝒰 ( S_ℓ )"))}, {M(e("A ( S )"))} = unimodalité de la couche</td></tr>
    </table>'''


# ------------------------------------------------------------------ bloc 2 : mesures et usages (ancien 2 + ancien 3)
def bloc2():
    rows = [("Leik", "crans jusqu’à la médiane", "lecture simple, linéaire, robuste : la minorité compte à sa taille", "on veut amplifier les petites minorités lointaines ; aveugle à l’au-delà de la médiane"),
            ("Gini", "écart entre deux votants", "repérer tôt une petite minorité, même voisine (pente double de celle de Leik)", "il faut distinguer 40/60 de 50/50 : Gini sature"),
            ("Tastle–Wierman", "écart de chacun à la moyenne", "punir fort les voix très éloignées de l’avis moyen", "le vote est structuré en camps : la référence est une moyenne fictive"),
            ("van der Eijk", "trous dans l’histogramme", "détecter une opinion coupée en blocs (polarisation)", "une minorité sans trou doit compter : aveugle à la taille des blocs")]
    tr = "\n".join(f'        <tr{" class=sel" if i == 0 else ""}><td><b>{a}</b>{" (défaut)" if i == 0 else ""}</td><td>{b}</td><td><span class="ok"></span>{c}</td><td><span class="ko"></span>{d}</td></tr>'
                   for i, (a, b, c, d) in enumerate(rows))
    gl = M(sub(e("d"), e("G")), e("≥"), DL) + " car " + M(e("4 F ( 1 − F ) ≥ 2 min ( F , 1 − F )"))
    return f'''    <div class="two" style="grid-template-columns:1fr 1.05fr">
      <div>
        <figure><img src="figures/p2_mesures.png" alt="Leik, Gini, Tastle–Wierman et van der Eijk sur six distributions : uniforme, centre plus extrêmes, clivage 2–4, neutre plus pour, voisins 3–4, 10 % à 4 et 90 % à 5"></figure>
        <p class="xs mute">Même {M(e("t"))} pour toutes ; 0 sur une unanimité, 1 sur un 50/50 aux extrêmes.</p>
      </div>
      <div>
        <table class="cmp why sm">
          <thead><tr><th>Mesure</th><th>ce qu’elle mesure</th><th>la choisir pour</th><th>l’éviter si</th></tr></thead>
          <tbody>
{tr}
          </tbody>
        </table>
        <p class="sm">Pour tout histogramme, {gl} ; égalité si chaque {M(Fc)} vaut 0, ½ ou 1. {tag("dem", "démontré")}</p>
        <p class="sm">Un même histogramme n’a pas le même {M(e("d"))} selon la mesure : les seuils se règlent après le redressement (bloc 4), qui ramène toutes les mesures dans le même triangle.</p>
      </div>
    </div>'''


# ------------------------------------------------------------------ bloc 4
def bloc4():
    return '''    <figure><img src="figures/p3_domaines.png" alt="Quatre histogrammes témoins, chacun repéré par une forme : rond pour l’unanimité, carré pour le rejet tiède, triangle pour les deux camps, losange pour l’uniforme. Les mêmes formes sont placées dans le domaine (t, d) de chaque mesure : Leik triangle à encoches de un quart, Gini cloche 4t(1−t), Tastle–Wierman cloche d’entropie, van der Eijk triangle à encoches de un huitième"></figure>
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
    return f'''    <p class="sm">Purement graphique : on étire verticalement le domaine {M(e("ℓ_m ( t ) ≤ d ≤ u_m ( t )"))} (bloc 3) pour que les points recouvrent tout le triangle.</p>
    <div class="eqb">{tr}</div>
    <div class="eqb">{w}</div>
    <table class="fm sm">
      <tr><th></th><th>{M(UU, e("( t )"))}</th><th>{M(ELL, e("( t )"))}, {x}</th></tr>
{tb}
    </table>
    <p class="sm">{M(e("t"))} inchangé, {M(e("d ↦"), dprime)} croissante à {M(e("t"))} fixé ({M(dprime, e("= 0"))} si {M(UU, e("="), ELL)}) : l’ordre des propositions ne change pas.</p>
    <figure><img src="figures/p5_ecrans.png" alt="Les quatre écrans après redressement : les nuages couvrent tout le triangle et les quatre histogrammes témoins y gardent leur forme, rond, carré, triangle, losange"></figure>
    <p class="xs mute">Mêmes formes qu’au bloc 3 : les quatre histogrammes témoins, sur chaque écran.</p>'''


# ------------------------------------------------------------------ bloc 6 : le triangle et la règle des trois disques
def bloc6():
    pik = e("π_k ( p )")
    rule = M(e("classe ( p ) ="), "<mrow><mo>{</mo><mtable columnalign=\"left left\">"
             f"<mtr><mtd>{mt('verdict du pôle ')}{under(mi('argmin'), e('k ∈ { D , A , R }'))}{sp('.25em')}{pik}</mtd><mtd>{mt('si ')}{Min('k')}{sp('.25em')}{pik}{e('≤ 0')}</mtd></mtr>"
             f"<mtr><mtd>{vname('uncertain')}</mtd><mtd>{mt('sinon')}</mtd></mtr></mtable></mrow>", block=True)
    pi_def = M(pik, e("="), rho("k", True), e("( p ) −"), subsup(e("r"), e("k"), e("2")), e("≤ 0"))
    return f'''    {hero_svg.build()}
    <div class="eqb hl">{rule}</div>
    <p class="sm"><b>Trois disques, deux rayons.</b> {M(rho("k"))} : distance du point au pôle {M(e("k"))} (côté du triangle = 1) ; {pi_def} dans le disque {M(e("k"))}. {M(RD)} règle To debate, un seul rayon {M(e("r_A = r_R ="), RC)} règle To adopt et To reject. Si deux disques se coupent, leur corde tranche (tirets). {tag("cho", "règle de l’interface")}</p>'''


# ------------------------------------------------------------------ bloc 7 : deux rayons par budgets
def bloc7():
    r_d = M(RD, e("="), sub(e("ρ"), row(e("D ,"), e("( N_D )"))))
    r_c = M(RC, e("="), sub(e("ρ"), row(e("A ,"), e("( N_A )"))))
    g = M(e("g = p_1 + p_2"))
    f = M(e("f = p_4 + p_5"))
    more = M(e("t ≥ 1 −"), "<msqrt>" + row(subsup(e("r"), e("C"), e("2")), e("−"), frac(e("3"), e("4")), sup(e("d ′"), e("2"))) + "</msqrt>")
    return f'''    <p class="sm">Les deux rayons se déduisent de deux budgets, par les distances {M(rho("D"))} et {M(rho("A"))} aux pôles (bloc 7). {tag("pro", "proposition")}</p>
    <ul class="pl sm">
      <li><b>{M(e("N_D"))} débats</b> possibles dans le temps imparti → {r_d}, la {M(e("N_D"))}-ième plus petite distance au pôle To debate.</li>
      <li><b>{M(e("N_A"))} propositions</b> applicables → {r_c}, la {M(e("N_A"))}-ième plus petite distance au pôle To adopt, hors du disque de débat. To reject reçoit le même rayon.</li>
      <li><b>α</b>, part maximale d’opposants, en garde-fou : {M(RC)} s’arrête avant la première proposition qui en compte plus ({g} côté To adopt, {f} côté To reject).</li>
    </ul>
    <figure><img src="figures/p7_seuils.png" alt="Sur 60 propositions synthétiques : les distances au pôle To debate triées, le budget de 12 débats donne le rayon r_D = {fr(R_D)} ; hors du disque de débat, les distances au pôle To adopt triées, le budget de 25 adoptions donne le rayon r_C = {fr(R_C)} ; les propositions à plus de alpha d’opposants sont hachurées, la première est au-delà du rayon"></figure>
    <p class="sm">60 propositions synthétiques, {M(e(f"N_D = {FP.ND} , N_A = {FP.NA} , α = {fr(FP.ALPHA)}"))} : {M(RD, e(f"= {fr(R_D)}"))}, {M(RC, e(f"= {fr(R_C)}"))} ; {COUNTS["debate"]} {VERDICT["debate"]}, {COUNTS["adopt"]} {VERDICT["adopt"]}, {COUNTS["reject"]} {VERDICT["reject"]}, {COUNTS["uncertain"]} {VERDICT["uncertain"]}. Le garde-fou ({M(RC, e(f"< {fr(T_.r_alpha)}"))}) ne joue pas ici.</p>
    <p class="sm"><b>Ce que l’arc change.</b> To adopt exige {more} : plus une proposition divise, plus elle doit être favorable. Un seuil droit ne regardait que {M(e("t"))}.</p>'''


# ------------------------------------------------------------------ bloc 8 : l'algorithme
def bloc8():
    p = np.array([38, 8, 4, 10, 40]) / 100
    t = float(G.tmean(p[None])[0]); d = float(G.leik_d(p[None])[0]); lo, up = (float(v) for v in G.bounds("leik", t))
    w = G.to_screen(t, d, "leik")
    rD, rA, rR = (float(v) for v in G.pole_dist(w))
    q34 = frac(e("3"), e("4"))
    dist = (M(rho("D", True), e("= ( t −"), frac(e("1"), e("2")), sup(e(")"), e("2")), e("+"), q34, sup(e("( 1 − d ′ )"), e("2"))) + " ; "
            + M(rho("A", True), e("="), sup(e("( 1 − t )"), e("2")), e("+"), q34, sup(e("d ′"), e("2"))) + " ; "
            + M(rho("R", True), e("="), sup(e("t"), e("2")), e("+"), q34, sup(e("d ′"), e("2"))))
    steps = [("Entrée", M(e("n = ( n_1 , … , n_K )")) + ", mesure m, budgets " + M(e("( N_D , N_A , α )")), "n = (156, 33, 16, 41, 166)"),
             ("Proportions", M(e("p_k = n_k /"), Sum("k"), e("n_k ,"), sp(), Fc, e("="), Sum("k ≤ c"), pk), "p = (0,38 ; 0,08 ; 0,04 ; 0,10 ; 0,40)"),
             ("Placer le point selon la mesure <span class='v'>m</span>", M(e("t ="), frK("1"), Sum("k"), e("( k − 1 )"), pk) + " commun ; " + M(e("d = d_m ( p )"))
              + " dépend de " + M(e("m")) + " : " + M(DL) + ", " + M(sub(e("d"), e("G"))) + ", " + M(sub(e("d"), e("TW"))) + " ou " + M(sub(e("d"), e("vdE"))) + " (bloc 1)",
              f"Leik : t = {fr(t, 3)}, d = {fr(d)}"),
             ("Transformer avec les bornes de <span class='v'>m</span>", M(dprime, e("= 2 min ( t , 1 − t )"), frac(row(e("d −"), ELL), row(UU, e("−"), ELL))) + " ; " + M(ELL, e(","), UU) + " propres à " + M(e("m")) + " (bloc 4)",
              f"Leik : d′ = 0,97 × 0,84 / 0,94 = {fr(w[1])}"),
             ("Distances aux trois pôles", dist, f"ρ_D = {fr(rD)}, ρ_A = {fr(rA)}, ρ_R = {fr(rR)}"),
             ("Rayons", M(RD, e(","), RC) + " depuis " + M(e("( N_D , N_A , α )")) + " sur toutes les propositions (bloc 6)", f"r_D = {fr(R_D)}, r_C = {fr(R_C)}"),
             ("Classe", "le disque qui contient le point ; s’il y en a deux, le plus petit " + M(rho("k", True), e("−"), subsup(e("r"), e("k"), e("2"))) + " ; aucun : Uncertain",
              f"ρ_D = {fr(rD)} ≤ r_D = {fr(R_D)} → To debate")]
    li = "\n".join(f'      <div class="st"><i>{i + 1}</i><div><b>{a}</b><div class="f">{b}</div><div class="exv">{c}</div></div></div>'
                   for i, (a, b, c) in enumerate(steps))
    assert rD <= R_D and str(G.classify_discs(w, R_D, R_C)) == "debate"
    return f'''    <div class="pipe">
{li}
    </div>
    <p class="xs mute">En gris : la proposition n° 17 du bloc 5, avec Leik. Dans le triangle de côté 1, le point a pour abscisse {M(e("t"))} et pour hauteur {M(frac("<msqrt><mn>3</mn></msqrt>", e("2")), dprime)} : d’où les trois distances.</p>'''


# ------------------------------------------------------------------ bloc MCP (bloc 8 du poster)
def bloc_mcp():
    rows = [("Interface", "la datavisualisation", "le serveur MCP"),
            ("Il reçoit", "une image : position, région, couleur", "du JSON : verdict, position, réglages"),
            ("Il agit", "déplace les deux rayons", "passe <code>debate_threshold</code> et <code>neutral_band</code>"),
            ("Il contrôle", "les axes et la légende", "la version, la méthode, l’empreinte des données")]
    tr = "\n".join(f"          <tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    tools = ", ".join(f"<code>{t}</code>" for t in mcp_svg.DOC_ORDER)
    return f'''    <p class="thesis">Le MCP est à l’agent ce que la datavisualisation est à l’humain : <span>une interface ergonomique pour interagir avec le collectif.</span></p>
    <div class="two">
      <figure class="dg">
        {mcp_svg.build()}
        <figcaption>Même méthode, deux interfaces : la datavisualisation rend les verdicts lisibles par l’œil, le serveur MCP les rend lisibles par un agent.</figcaption>
      </figure>
      <div>
        <p class="md"><b>MCP</b> (Model Context Protocol) : protocole ouvert par lequel un agent découvre des outils et les appelle. Le serveur <code>selene-mcp</code> lui donne le triangle des verdicts.</p>
        <table class="cmp">
          <thead><tr><th></th><th>L’humain</th><th>L’agent</th></tr></thead>
          <tbody>
{tr}
          </tbody>
        </table>
        <p class="md"><b>One-to-many.</b> Une conversation relie un agent à un humain. Par le MCP, un seul agent lit l’avis de N humains à la fois (<i>one agent to many humans</i>), et seulement en agrégat : le serveur ne reçoit que des histogrammes, jamais un vote individuel.</p>
        <p class="md"><b>Sept outils, en lecture seule</b> : {tools}. Chaque réponse rappelle ses réglages : elle peut être recalculée. {tag("num", "vérifié")}</p>
        <p class="xs mute">Source : <code>services/mcp</code> du dépôt <code>civiqhub-selene</code>, 0.1.0.dev0 ; image publique <code>ghcr.io/civiqhub/selene-mcp</code> (pied de page).</p>
      </div>
    </div>'''


def rows():
    return f'''<!-- ============================ RANGÉE 1 ============================ -->
<div class="row">
{blk(1, "Le repère : position et dissensus", bloc1(), "s2")}
{blk(2, "Quatre mesures de dissensus : à quoi sert chacune", bloc2(), "s2")}
</div>

<!-- ============================ RANGÉE 2 ============================ -->
<div class="row">
{blk(3, "Quatre histogrammes, quatre mesures, quatre domaines", bloc4(), "s2")}
{blk(4, "Redresser chaque domaine en triangle", bloc5())}
{blk(5, "Le triangle des verdicts", bloc6(), "hero")}
</div>

<!-- ============================ RANGÉE 3 ============================ -->
<div class="row">
{blk(6, "Régler les deux rayons par des budgets", bloc7())}
{blk(7, "L’algorithme, de l’histogramme à la classe", bloc8())}
{blk(8, "Le MCP : l’interface de l’agent avec le collectif", bloc_mcp(), "s2 mcp")}
</div>
'''
