"""Assemble verdicts/poster.html (poster A0 paysage, une page autonome) à partir de gabarit + triangle central.
Usage : python build_poster.py   (après figures_poster.py)"""
import os
import sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hero_svg  # noqa: E402

CSS = r"""
@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/inter-latin-ext-wght-normal.woff2) format("woff2-variations");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/inter-greek-wght-normal.woff2) format("woff2-variations");unicode-range:U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF}
@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/inter-latin-wght-normal.woff2) format("woff2-variations");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Inter";font-style:italic;font-weight:100 900;font-display:swap;src:url(fonts/inter-latin-wght-italic.woff2) format("woff2-variations");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Bricolage Grotesque";font-style:normal;font-weight:200 800;font-display:swap;src:url(fonts/bricolage-grotesque-latin-ext-opsz-normal.woff2) format("woff2-variations");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:"Bricolage Grotesque";font-style:normal;font-weight:200 800;font-display:swap;src:url(fonts/bricolage-grotesque-latin-opsz-normal.woff2) format("woff2-variations");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
:root{color-scheme:light dark;
--page:light-dark(#DCDCD8,#0B0B0B);--paper:light-dark(#EFEFED,#161616);--card:light-dark(#FFFFFF,#202020);--soft:light-dark(#F3F3F1,#2A2A2A);
--ink:light-dark(#171717,#ECECEA);--ink2:light-dark(#3A3A3A,#C9C9C6);--mute:light-dark(#5F5F5F,#A3A3A0);--hair:light-dark(#D4D4D1,#3A3A3A);
--carbon:#171717;--onc:#FFFFFF;--hbar:light-dark(#171717,#333331);
--debate:#9B5DE5;--debate-fg:light-dark(#6B3AB8,#C4A3F5);
--adopt:light-dark(#285786,#4794DF);--adopt-fg:light-dark(#285786,#7FB0EA);
--reject:#D97858;--reject-fg:light-dark(#A9482C,#F0A58C);
--indiff:light-dark(#E3DEDE,#4A4444);--unsure:light-dark(#5E6674,#A9B0BD);
--okc:light-dark(#3F7A58,#74D69F);--koc:light-dark(#C23B6E,#F08AAE);
--lk1:#D97858;--lk2:#FFA67C;--lk3:light-dark(#E3DEDE,#8A8282);--lk4:#4794DF;--lk5:light-dark(#285786,#4A6EC0);
--b-dem:light-dark(#171717,#ECECEA);--b-num:light-dark(#1F6E7D,#6FC3D2);--b-cho:light-dark(#7A5A00,#E0B850);--b-hyp:light-dark(#3A3A3A,#C9C9C6);
--code:light-dark(#F3F3F1,#1A1A1A);--figbg:#fff;--disp:"Bricolage Grotesque","Inter",system-ui,sans-serif}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html,body{margin:0}
body{background:var(--page);color:var(--ink);font:16px/1.5 Inter,"Inter Display",system-ui,sans-serif;overflow-x:clip}
.bar{position:sticky;top:0;z-index:5;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;justify-content:space-between;padding:10px max(2vw,16px);background:var(--card);border-bottom:1px solid var(--hair);font-size:15px}
.bar b{font-weight:700}
.bar .zoom{display:flex;gap:6px}
.bar button{font:600 14px Inter,system-ui,sans-serif;min-height:36px;padding:0 14px;border-radius:8px;border:1px solid var(--hair);background:var(--card);color:var(--ink);cursor:pointer}
.bar button[aria-pressed=true]{background:var(--ink);color:var(--card);border-color:var(--ink)}
.bar button:focus-visible{outline:3px solid var(--lk4);outline-offset:2px}
.stage{overflow:auto;padding:16px max(2vw,16px)}
.fit{position:relative;margin-inline:auto}
.poster{position:absolute;top:0;left:0;width:5945px;height:4205px;transform-origin:0 0;background:var(--paper);color:var(--ink);font-size:33px;line-height:1.38;
 display:grid;grid-template-rows:240px 1170px 1240px 1060px 330px;gap:32px;padding:0 56px 34px;box-shadow:0 2px 12px rgba(0,0,0,.18)}
.tband{margin:0 -56px;background:var(--carbon);color:var(--onc);display:grid;grid-template-columns:1fr auto;gap:70px;align-items:center;padding:0 80px}
.kick{margin:0 0 6px;font-size:29px;line-height:1.2;color:#BDBDBA;font-weight:500;letter-spacing:.01em;white-space:nowrap}
.kick b{font-family:var(--disp);font-weight:800;font-size:36px;letter-spacing:.14em;color:#fff;margin-right:12px}
.kick b::after{content:"·";color:#C4A3F5;margin-left:12px;letter-spacing:0}
.kick em{font-style:normal;font-weight:800;color:#C4A3F5}
.tband h1{margin:0;font-family:var(--disp);font-size:134px;line-height:1;letter-spacing:-.02em;font-weight:800}
.tband .sub{margin:12px 0 0;font-family:var(--disp);font-size:37px;line-height:1.25;font-weight:400;color:#D8D8D6}
.tband .sub b{color:#fff;font-weight:700}
.tmeta{display:flex;align-items:center;gap:44px;text-align:right;color:#D8D8D6}
.who{display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.who .lbl{font-size:24px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#C4A3F5;line-height:1}
.who .names{margin:0;font-family:var(--disp);font-size:42px;font-weight:600;line-height:1.2;color:#fff;letter-spacing:-.005em}
.who .names i{font-style:normal;color:#C4A3F5;margin:0 .45em;font-weight:400}
.who .ev{display:flex;align-items:center;gap:22px;font-size:27px;line-height:1.2;color:#BDBDBA;margin-top:6px}
.tmeta .rule{width:2px;align-self:stretch;margin:36px 0;background:rgba(255,255,255,.22)}
.adopt-logo{display:block;width:196px;height:196px;border-radius:26px;box-shadow:0 0 0 2px rgba(255,255,255,.14)}
.draft{display:inline-block;padding:4px 16px;border:3px dashed #C4A3F5;color:#DCC8FA;border-radius:8px;font-weight:700;font-size:28px}
.row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:36px;min-height:0}
.blk{background:var(--card);display:flex;flex-direction:column;min-height:0;overflow:hidden}
.blk>h2{margin:0;background:var(--hbar);color:var(--onc);font-family:var(--disp);font-size:46px;line-height:1.1;font-weight:700;letter-spacing:-.01em;padding:14px 28px;display:flex;align-items:baseline;gap:16px;flex:none}
.blk>h2 .n{font-weight:800;color:#C4A3F5}
.bd{padding:18px 26px 20px;display:flex;flex-direction:column;gap:12px;min-height:0;flex:1}
.bd>*{margin:0}
.s2{grid-column:span 2}.s3{grid-column:span 3}
p{margin:0}
.sm{font-size:29px;line-height:1.36}
.xs{font-size:26px;line-height:1.32}
.md{font-size:33px;line-height:1.36}
table.cmp{border-collapse:collapse;width:100%}
table.cmp th{text-align:left;font-weight:700;font-size:25px;color:var(--mute);border-bottom:4px solid var(--ink);padding:4px 8px}
table.cmp td{padding:8px 8px;border-bottom:2px solid var(--hair);vertical-align:top;line-height:1.25}
table.cmp tr.sel td{background:color-mix(in srgb,var(--b-cho) 10%,var(--card));border-bottom-color:var(--b-cho)}
.mute{color:var(--mute)}
b,strong{font-weight:700}
code,.mono{font-family:"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace;font-size:.84em}
.v{font-style:italic;font-family:"STIX Two Text","Cambria Math","Times New Roman",serif;font-size:1.1em}
sub,sup{font-size:.66em;line-height:0}
.eq{background:var(--soft);border-left:8px solid var(--ink);padding:12px 22px;font-family:"STIX Two Text","Cambria Math","Times New Roman",serif;font-size:50px;line-height:1.25;letter-spacing:.01em;white-space:nowrap}
.eq.big{font-size:56px;border-left-color:var(--debate)}
.eq.mid{font-size:40px}
.eq small{font:500 28px Inter,sans-serif;color:var(--mute);letter-spacing:0}
.b{display:inline-block;font:700 21px/1 Inter,sans-serif;padding:5px 10px 4px;border-radius:6px;vertical-align:4px;white-space:nowrap;margin-left:6px}
.b.dem{background:var(--b-dem);color:var(--card)}
.b.num{background:var(--b-num);color:var(--card)}
.b.cho{border:2.5px solid var(--b-cho);color:var(--b-cho);padding:3px 8px 2px}
.b.hyp{border:2.5px dashed var(--b-hyp);color:var(--b-hyp);padding:3px 8px 2px}
.b.pro{border:2.5px solid var(--mute);color:var(--mute);padding:3px 8px 2px}
figure{margin:0;background:var(--figbg);border:1px solid var(--hair);flex:none}
figure img{display:block;width:100%;height:auto}
.hero svg{width:100%;height:auto;display:block;background:var(--card)}
.hero svg text{paint-order:stroke;stroke:var(--card);stroke-width:8px;stroke-linejoin:round;fill:var(--ink)}
.tk{font:800 56px Inter,sans-serif}.trg{font:700 38px Inter,sans-serif}.ts{font:500 28px Inter,sans-serif}.tx{font:500 28px Inter,sans-serif}
.tl{font:700 32px Inter,sans-serif}.tc{font:600 28px Inter,sans-serif}.tu{font:700 32px Inter,sans-serif;fill:var(--unsure)!important}
.hero svg text.tdeb{font:700 34px Inter,sans-serif;fill:var(--debate-fg)}
.pseudo{background:var(--code);border:1px solid var(--hair);padding:12px 18px;font-family:"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace;font-size:28px;line-height:1.42;white-space:pre-wrap;overflow-wrap:anywhere}
.pseudo .k{font-weight:700}.pseudo .c{color:var(--mute)}
.pseudo.rule{margin:0 18px;font-size:31px;white-space:pre;line-height:1.5}
.pseudo.snip{font-size:27px;white-space:pre-wrap}
ol.prior{margin:0;padding:0;list-style:none;counter-reset:p;display:flex;flex-direction:column;gap:14px}
ol.prior li{counter-increment:p;display:grid;grid-template-columns:62px 1fr;gap:6px 14px;align-items:start}
ol.prior li::before{content:counter(p);font:800 40px/1 Inter,sans-serif;background:var(--carbon);color:#fff;width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center}
ol.prior li b{display:block;font-size:37px;line-height:1.2}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.card{border:3px solid var(--hair);padding:12px 20px;background:var(--card)}
.card.A{border-top:12px solid var(--ink)}.card.B{border-top:12px solid var(--mute)}
.card h3{margin:0 0 6px;font-family:var(--disp);font-size:40px;line-height:1.15;font-weight:700}
.card .f{font-family:"STIX Two Text","Cambria Math",serif;font-size:36px;line-height:1.25}
.ok,.ko{font-weight:700}.ok::before,.ko::before{font-weight:800;margin-right:.25em}.ok::before{content:"✓";color:var(--okc)}.ko::before{content:"✗";color:var(--koc)}
.reco{border:5px solid var(--b-cho);background:color-mix(in srgb,var(--b-cho) 8%,var(--card));padding:10px 22px}
.reco b{color:var(--b-cho)}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.three>div{border-top:8px solid var(--ink);padding-top:6px}
.pipe{display:flex;flex-direction:column;gap:9px}
.st{display:grid;grid-template-columns:54px 1fr;gap:4px 14px;align-items:center;background:var(--soft);padding:8px 14px}
.st i{font:800 34px/1 Inter,sans-serif;font-style:normal;background:var(--carbon);color:#fff;width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.st b{font-size:35px;line-height:1.15;display:block}
.st code{font-size:28px;display:block;overflow-wrap:anywhere}
.bband{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) minmax(0,4.2fr) auto;gap:12px 30px;background:var(--card);padding:12px 28px;border-top:12px solid var(--carbon);min-height:0;overflow:hidden}
.take .k{font-family:var(--disp);font-size:48px;font-weight:800;line-height:1.05;letter-spacing:-.02em;margin-bottom:2px}
.take p{font-size:31px;line-height:1.3}
.refs{font-size:20.5px;line-height:1.22;columns:3;column-gap:22px}
.refs h3{column-span:all;margin:0 0 2px;font-size:25px;line-height:1.2}
.refs p{margin:0 0 3px;break-inside:avoid}
.logos{grid-column:6;grid-row:1/3;align-self:stretch;display:flex;align-items:center;gap:38px;background:#fff;border:2px solid var(--hair);border-radius:18px;padding:0 34px}
.logos img{display:block;width:auto;flex:none}
.logos .sep{width:2px;align-self:stretch;margin:34px 0;background:#E2E2DF;flex:none}
.foot{grid-column:1/6;font-size:21px;line-height:1.2;color:var(--mute);display:flex;justify-content:space-between;gap:20px}
@media print{
 @page{size:1189mm 841mm;margin:0}
 :root{color-scheme:light}
 html,body{width:1189mm;height:840mm;overflow:hidden}
 body{background:#fff}
 .bar{display:none}
 .stage{padding:0;overflow:visible}
 .fit{width:1189mm!important;height:840mm!important;margin:0;overflow:hidden}
 .poster{transform:scale(calc(1189 * 3.7795275591 / 5945))!important;box-shadow:none}
}
"""

BODY = r"""
<div class="bar" role="toolbar" aria-label="Affichage du poster">
  <span><b>Le triangle des verdicts</b> · poster A0 paysage, 1189 × 841 mm · brouillon du 3 déc. 2026</span>
  <span class="zoom">
    <button type="button" id="zFit" aria-pressed="true">Ajuster à la largeur</button>
    <button type="button" id="z50" aria-pressed="false">50 %</button>
    <button type="button" id="z100" aria-pressed="false">100 %</button>
  </span>
</div>
<div class="stage" id="stage"><div class="fit" id="fit"><article class="poster" id="poster">

<header class="tband">
  <div>
    <p class="kick"><b>SELENE</b><em>S</em>emantic and <em>E</em>ntropic <em>L</em>ikert <em>E</em>mbeddings across a <em>N</em>etwork of <em>E</em>ntities</p>
    <h1>Le triangle des verdicts</h1>
    <p class="sub">De l’histogramme de votes au verdict, calcul par calcul : <b>transport ordinal</b> · <b>Leik ou Gini</b> · <b>géométrie du bord de consensus</b> · <b>décision bayésienne</b> · <b>réglage automatique</b></p>
  </div>
  <div class="tmeta">
    <div class="who">
      <span class="lbl">Participants</span>
      <p class="names">Baptiste Vallée<i>·</i>Valentin Potié<i>·</i>Alexandre Noël</p>
      <p class="names">Basile Plus<i>·</i>Yanis Gomes</p>
      <div class="ev"><span class="draft">Proposition, pas une décision actée</span><span>Adopt AI Hackathons 2026, Grand Palais, Paris</span></div>
    </div>
    <span class="rule"></span>
    <img class="adopt-logo" src="assets/logos/adopt-ai.png" alt="Logo Adopt AI" width="196" height="196">
  </div>
</header>

<!-- ============================ RANGÉE 1 ============================ -->
<div class="row">

<section class="blk">
  <h2><span class="n">1</span> Le transport ordinal</h2>
  <div class="bd">
    <div class="eq big">W₁(<span class="v">p</span>, <span class="v">q</span>) = Σ<sub style="font-size:.5em">c=1…4</sub> | F<sub><span class="v">c</span></sub>(<span class="v">p</span>) − F<sub><span class="v">c</span></sub>(<span class="v">q</span>) |</div>
    <p class="sm"><b>F<sub>c</sub> = p₁ + … + p<sub>c</sub></b> : part des votes au cran <span class="v">c</span> ou en dessous. W₁ est le <b>nombre moyen de crans</b> à déplacer pour passer de <span class="v">p</span> à <span class="v">q</span> (un cran coûte 1) : en dimension 1, c’est la norme ℓ¹ des cumulées (Vallender 1974). <span class="b dem">démontré</span></p>
    <div class="eq mid">d<sub>L</sub> = ½ · min<sub><span class="v">j</span></sub> W₁(<span class="v">p</span>, <span class="v">u</span><sub><span class="v">j</span></sub>) = ½ · E|X − méd| = ½ Σ min(F<sub><span class="v">c</span></sub>, 1−F<sub><span class="v">c</span></sub>)</div>
    <p class="sm"><b>Leik</b> = distance en crans à l’unanimité la plus proche <span class="v">u</span><sub><span class="v">j</span></sub> (tous au cran <span class="v">j</span>), sur [0, 1]. <span class="b num">vérifié</span></p>
    <figure><img src="figures/p1_transport.png" alt="Histogramme de votes, écarts à la médiane en crans, et les mêmes écarts sur les cumulées : la somme vaut 1,10 cran"></figure>
  </div>
</section>

<section class="blk">
  <h2><span class="n">2</span> Leik ou Gini : une recette, deux courbes</h2>
  <div class="bd">
    <figure><img src="figures/p2_leik_gini.png" alt="Courbes φ de Leik (linéaire) et de Gini (quadratique) et quatre histogrammes de référence avec leurs deux mesures"></figure>
    <p class="sm">La dispersion <span class="v">d</span> est la moyenne d’un désaccord <span class="v">φ</span>(F) sur les 4 seuils. <b>Leik est linéaire</b>, <b>Gini est quadratique</b> : il gonfle les petites minorités. 10 % de dissidents valent 20 % pour Leik, 36 % pour Gini.</p>
  </div>
</section>

<section class="blk s2">
  <h2><span class="n">3</span> Géométrie du biais : une cloche, une cloche, un triangle</h2>
  <div class="bd">
    <figure><img src="figures/p3_hexbin_cartes.png" alt="Trois cartes hexbin de la position moyenne et de la dispersion de 600 000 histogrammes : cloche pour la variance, cloche pour Gini, triangle pour Leik"></figure>
    <div class="three sm">
      <div><b>Variance</b> : la masse s’amasse au milieu (29 % au-dessus de ½) et suppose des intervalles égaux entre niveaux.</div>
      <div><b>Gini</b> : la masse colle au sommet de la cloche (86 % au-dessus de ½) : <b>biais intrinsèque vers « Débattre »</b>. <span class="b dem">démontré</span></div>
      <div><b>Leik</b> : bords droits, 50 % au-dessus de ½. L’image est un <b>triangle</b>, affine vers l’écran, avec 4 encoches inatteignables (25 % de l’aire). <span class="b dem">démontré</span></div>
    </div>
  </div>
</section>

</div>

<!-- ============================ RANGÉE 2 ============================ -->
<div class="row">

<section class="blk">
  <h2><span class="n">4</span> L’a priori qualitatif de Leik</h2>
  <div class="bd">
    <p class="md">Retenir Leik, c’est poser quatre hypothèses sur ce qu’est un désaccord. <span class="b cho">choix de modélisation</span></p>
    <ol class="prior md">
      <li><div><b>Un désaccord est un coût de transport.</b> Il vaut la part de votants à déplacer, en crans, pour atteindre le consensus le plus proche.</div></li>
      <li><div><b>Linéaire, pas convexe.</b> Une minorité de 10 % pèse 20 %, deux fois sa taille, et non 36 % comme chez Gini. Un extrême lointain n’est pas sur-pondéré comme avec la variance.</div></li>
      <li><div><b>Ancré sur la médiane.</b> Le consensus de référence est la médiane, pas la moyenne : robuste aux valeurs extrêmes.</div></li>
      <li><div><b>Un cran, un poids.</b> Chaque seuil compte pareil : aucune distance supposée entre « plutôt » et « tout à fait », mais aucune hiérarchie entre seuils non plus.</div></li>
    </ol>
    <table class="cmp sm">
      <thead><tr><th>Mesure</th><th>a priori qualitatif</th><th>à l’écran</th></tr></thead>
      <tbody>
        <tr><td><b>Variance</b></td><td>niveaux équidistants, écart au carré</td><td>cloche centrée</td></tr>
        <tr><td><b>Gini</b></td><td>minorités gonflées (quadratique)</td><td>cloche haute : 95 % en Débattre</td></tr>
        <tr class="sel"><td><b>Leik</b></td><td>coût linéaire, ancré sur la médiane</td><td>triangle à 4 encoches : 75 %</td></tr>
      </tbody>
    </table>
    <p class="md"><b>Le prix à l’écran.</b> Un triangle à 4 encoches, qu’il faut redresser (B) ou contourner (A). Et l’a priori uniforme n’est pas neutre : à τ = 0,40, 75 % des histogrammes aléatoires tombent en Débattre.</p>
    <p class="xs mute"><b>Vocabulaire.</b> Gini ordinal = écart moyen de Gini = IOV de Berry–Mielke. À ne pas confondre avec l’IQV de Gini–Simpson, nominal, qui ignore l’ordre.</p>
  </div>
</section>

<section class="blk s2">
  <h2><span class="n">5</span> Du triangle de Leik à l’écran : deux transformations candidates</h2>
  <div class="bd">
    <figure><img src="figures/p4_hexbin_ecrans.png" alt="Quatre hexbins sur le triangle : Gini par seuils, Leik brut avec encoches, A camps, B Leik redressé, avec la part des histogrammes en Débattre"></figure>
    <div class="cards">
      <div class="card A">
        <h3>A · camps pour / neutre / contre</h3>
        <div class="f"><span class="v">g</span> = p₁+p₂, <span class="v">n</span> = p₃, <span class="v">f</span> = p₄+p₅, <span class="v">m</span> = min(<span class="v">f</span>, <span class="v">g</span>)<br>w = (<span class="v">g</span>−<span class="v">m</span>+<span class="v">n</span>/2 , 2<span class="v">m</span> , <span class="v">f</span>−<span class="v">m</span>+<span class="v">n</span>/2)</div>
        <p class="sm"><span class="ok">Bijection</span> (<span class="v">g</span>, <span class="v">n</span>, <span class="v">f</span>) → triangle, couverture 100 %, sans atome. <span class="ko">Perd l’intensité</span> : 4 et 5 au même point, rail à 3 repères au lieu de 5. <span class="b dem">démontré</span></p>
      </div>
      <div class="card B">
        <h3>B · Leik redressé</h3>
        <div class="f"><span class="v">t</span> = Σ(<span class="v">k</span>−1)p<sub><span class="v">k</span></sub>/4, <span class="v">d</span> = d<sub>L</sub> ; σ affine par morceaux sur 6 triangles (D, S<sub><span class="v">i</span></sub>, S<sub><span class="v">i</span>+1</sub>) → (D, T<sub><span class="v">i</span></sub>, T<sub><span class="v">i</span>+1</sub>)</div>
        <p class="sm"><span class="ok">Garde l’intensité</span>, 5 repères. <span class="ko">0,52 % de la masse</span> tombe exactement sur un sommet : ½ 4|5 s’affiche comme l’unanimité 5. <span class="b dem">démontré</span></p>
      </div>
    </div>
    <div class="reco sm"><b>Recommandation, à valider.</b> A pour la position et le verdict (réglage en mots : camp minoritaire ≥ τ/2), l’intensité encodée à part. Erreur à n = 15 sans Incertain : 0,19 (A) contre 0,23 (B). <span class="b cho">choix de modélisation</span></div>
  </div>
</section>

<section class="blk hero">
  <h2><span class="n">6</span> Le triangle et sa règle de décision</h2>
  <div class="bd" style="padding:6px 8px 12px;gap:10px">
    {{HERO}}
    <div class="pseudo rule"><span class="k">si</span>    w<sub>D</sub> ≥ τ     → <b>To debate</b>
<span class="k">sinon si</span> |e| &lt; δ     → indifférent
<span class="k">sinon si</span> e &gt; 0       → <b>To adopt</b>
<span class="k">sinon</span>              → <b>To reject</b>      <span class="c">e = w<sub>A</sub> − w<sub>R</sub></span></div>
    <p class="xs mute" style="padding:0 18px">Cercles pleins : 7 propositions d’exemple, données synthétiques, projection A. Cercle en pointillé et nuage : une proposition <b>Uncertain</b>.</p>
  </div>
</section>

</div>

<!-- ============================ RANGÉE 3 ============================ -->
<div class="row">

<section class="blk s2">
  <h2><span class="n">7</span> Auto-configuration des 4 réglages : τ, δ, minimum de votes, certitude</h2>
  <div class="bd">
    <figure><img src="figures/p6_autoconfig.png" alt="Quatre panneaux : plus grand trou pour τ, pour δ, flou selon n pour le minimum de votes, et instabilité de τ au rééchantillonnage"></figure>
    <div class="cards" style="grid-template-columns:1.1fr 1fr">
      <div class="pseudo"><span class="k">1</span> τ ← milieu du plus grand trou des w<sub>D</sub> dans [0,30 ; 0,55]
<span class="k">2</span> δ ← idem sur |w<sub>A</sub> − w<sub>R</sub>|, points sous τ, [0,05 ; 0,25]
<span class="k">3</span> flou<sub>j</sub> ← rayon à 95 % des positions rééchantillonnées
<span class="k">4</span> minN ← plus petit n tel que médiane(flou) ≤ δ au-delà
<span class="k">5</span> certitude ← 0,80  <span class="c"># fixe : règle de Chow</span></div>
      <div class="md"><b class="ko">Limites</b> <span class="b num">vérifié</span> : τ = 0,41 ne bat le 2ᵉ trou que de 0,003 ; au rééchantillonnage τ ∈ [0,32 ; 0,53] ; flou et δ n’ont pas la même unité ; sous A : τ 0,35, δ 0,12, minN 150.<br><b class="ok">Pistes</b> : coupure de Jenks ou d’Otsu, n’afficher que si τ est stable (≥ 80 % des tirages), minN par coût de Chow.</div>
    </div>
  </div>
</section>

<section class="blk">
  <h2><span class="n">8</span> Fréquentiste ou bayésien ?</h2>
  <div class="bd">
    <p class="sm"><b>Bootstrap</b> : fréquence de stabilité, sur-confiante à petit n (un niveau à 0 vote reste à 0). <b style="white-space:nowrap">Dirichlet(c + ½)</b> : probabilité, sachant les votes, que le verdict tienne ; calibrée (ECE 0,02 à n = 15). <b class="ok">Reco</b> : bayésien, point plug-in, <b>Incertain sous 80 %</b> (règle de Chow). <span class="b cho">choix de modélisation</span></p>
    <figure><img src="figures/p5_halos_erreur.png" alt="Deux nuages a posteriori à n = 15 et n = 60 avec leur certitude, et l'erreur de verdict selon n avec et sans état Incertain"></figure>
  </div>
</section>

<section class="blk">
  <h2><span class="n">9</span> Rendre le calcul transparent</h2>
  <div class="bd">
    <div class="pipe">
      <div class="st"><i>1</i><div><b>comptes c</b><code>VoteCounts</code></div></div>
      <div class="st"><i>2</i><div><b>cumulées F, W₁</b><code>cumulative_shares</code></div></div>
      <div class="st"><i>3</i><div><b>(t, d) : Leik, Gini, camps</b><code>leik(), gini(), camps() <span class="b pro">proposé</span></code></div></div>
      <div class="st"><i>4</i><div><b>poids w, transformation</b><code>triangle_weights(…, "camps") <span class="b pro">proposé</span></code></div></div>
      <div class="st"><i>5</i><div><b>verdict + certitude</b><code>judge(c, τ, δ, seed) <span class="b pro">proposé</span></code></div></div>
      <div class="st"><i>6</i><div><b>provenance</b><code>version · graine · fingerprint</code></div></div>
    </div>
    <div class="pseudo snip"><span class="c"># API proposée : pas encore dans civiqhub-selene</span>
v = judge(VoteCounts([1, 1, 3, 6, 4]),
          tau=0.40, delta=0.15, seed=20261203)
v.verdict, v.certainty   <span class="c"># Uncertain, 0,67</span></div>
    <p class="md"><b>Perspectives.</b> Co-clustering (blocs de votants, propositions ponts) et HDBSCAN : hors verdict, car HDBSCAN trouve des clusters dans du bruit. Agrégats seulement, aucune appartenance individuelle exposée. <span class="b hyp">hypothèse</span></p>
  </div>
</section>

</div>

<!-- ============================ BANDEAU BAS ============================ -->
<footer class="bband">
  <div class="take"><div class="k">1 cran = 1</div><p>Une seule formule, W₁ = Σ|ΔF|, porte Leik et tout le reste.</p></div>
  <div class="take"><div class="k">Linéaire</div><p>Leik compte les minorités à leur taille ; Gini les gonfle et pousse tout vers Débattre.</p></div>
  <div class="take"><div class="k">25 % d’impossible</div><p>Le triangle de Leik a 4 encoches : A ou B pour ne jamais les montrer.</p></div>
  <div class="take"><div class="k">Incertain d’abord</div><p>Certitude ≥ 80 % ou pas de verdict ; les réglages automatiques restent des suggestions.</p></div>
  <div class="refs">
    <h3>Références (toutes vérifiées en ligne)</h3>
    <p>Aitchison J. (1982). <i>JRSS B</i> 44(2), 139–160.</p>
    <p>Allison R. A., Foster J. E. (2004). <i>J. Health Econ.</i> 23(3), 505–524.</p>
    <p>Balinski M., Laraki R. (2007). <i>PNAS</i> 104(21), 8720–8725.</p>
    <p>Blair J., Lacy M. G. (2000). <i>Sociol. Methods Res.</i> 28(3), 251–280.</p>
    <p>Campello R. et al. (2013). HDBSCAN. <i>PAKDD</i>, LNCS, 160–172.</p>
    <p>Chow C. K. (1970). <i>IEEE Trans. Inf. Theory</i> 16(1), 41–46.</p>
    <p>Correll M., Moritz D., Heer J. (2018). <i>CHI 2018</i>.</p>
    <p>Dryzek J. S., List C. (2003). <i>Br. J. Polit. Sci.</i> 33(1), 1–28.</p>
    <p>Esteban J.-M., Ray D. (1994). <i>Econometrica</i> 62(4), 819–851.</p>
    <p>Fisher W. D. (1958). <i>JASA</i> 53(284), 789–798.</p>
    <p>Gelman A. et al. (2013). <i>Bayesian Data Analysis</i>, 3e éd.</p>
    <p>Govaert G., Nadif M. (2013). <i>Co-Clustering</i>. Wiley-ISTE.</p>
    <p>Jeffreys H. (1946). <i>Proc. R. Soc. A</i> 186, 453–461.</p>
    <p>Leik R. K. (1966). <i>Pac. Sociol. Rev.</i> 9(2), 85–90.</p>
    <p>Liddell T. M., Kruschke J. K. (2018). <i>J. Exp. Soc. Psychol.</i> 79, 328–348.</p>
    <p>Munzner T. (2014). <i>Visualization Analysis and Design</i>.</p>
    <p>Otsu N. (1979). <i>IEEE Trans. SMC</i> 9(1), 62–66.</p>
    <p>Peyré G., Cuturi M. (2019). <i>Found. Trends ML</i> 11(5–6), 355–607.</p>
    <p>Rubin D. B. (1981). <i>Ann. Stat.</i> 9(1), 130–134.</p>
    <p>Small C. et al. (2021). Polis. <i>Recerca</i> 26(2), 1–26.</p>
    <p>Tastle W. J., Wierman M. J. (2007). <i>Int. J. Approx. Reason.</i> 45(3), 531–545.</p>
    <p>Vallender S. S. (1974). <i>Theory Probab. Appl.</i> 18(4), 784–786.</p>
    <p>van der Eijk C. (2001). <i>Qual. Quant.</i> 35(3), 325–341.</p>
    <p>Wojcik S. et al. (2022). Birdwatch. arXiv:2210.15723.</p>
  </div>
  <div class="logos" aria-label="Institutions">
    <img src="assets/logos/polytechnique.png" alt="École polytechnique, Université Paris-Saclay" height="232">
    <span class="sep"></span>
    <img src="assets/logos/hec-paris.png" alt="HEC Paris" height="128">
    <span class="sep"></span>
    <img src="assets/logos/ens-paris-saclay.png" alt="École normale supérieure Paris-Saclay" height="128">
    <span class="sep"></span>
    <img src="assets/logos/mva.png" alt="Master Mathématiques, Vision, Apprentissage (MVA)" height="214">
  </div>
  <div class="foot"><span><b>Brouillon, proposition du 3 déc. 2026.</b> Données synthétiques uniquement, aucune appartenance individuelle. Dossier mathématique, scripts et graine 20261203 dans <code>verdicts/</code>.</span><span>SELENE · Semantic and Entropic Likert Embeddings across a Network of Entities · Apache-2.0</span></div>
</footer>

</article></div></div>

<script>
{
const W = 5945, H = 4205;
const poster = document.getElementById('poster');
const fit = document.getElementById('fit');
const stage = document.getElementById('stage');
const btns = {fit: document.getElementById('zFit'), 50: document.getElementById('z50'), 100: document.getElementById('z100')};
let mode = 'fit';
try { mode = localStorage.getItem('poster-zoom') || 'fit'; } catch (e) {}
const apply = () => {
  const avail = Math.max(320, stage.clientWidth - 2 * Math.max(16, stage.clientWidth * 0.02));
  const s = mode === 'fit' ? avail / W : (+mode) / 100;
  poster.style.transform = 'scale(' + s + ')';
  fit.style.width = (W * s) + 'px';
  fit.style.height = (H * s) + 'px';
  Object.entries(btns).forEach(([k, b]) => b.setAttribute('aria-pressed', String(k === mode)));
};
Object.entries(btns).forEach(([k, b]) => b.addEventListener('click', () => {
  mode = k;
  try { localStorage.setItem('poster-zoom', k); } catch (e) {}
  apply();
}));
new ResizeObserver(apply).observe(stage);
apply();
}
</script>
"""

HEAD = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Le triangle des verdicts</title>
<style>%s</style>
</head>
<body>
""" % CSS


def main():
    html = HEAD + BODY.replace("{{HERO}}", hero_svg.build()) + "\n</body>\n</html>\n"
    out = os.path.join(os.path.dirname(HERE), "poster.html")
    open(out, "w").write(html)
    print("écrit", out, len(html))


if __name__ == "__main__":
    main()
