"""Assemble verdicts/poster.html (poster A0 paysage, une page autonome) à partir de gabarit + triangle central.
Usage : python build_poster.py   (après figures_poster.py)"""
import os
import sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hero_svg
import sections  # noqa: E402

CSS = r"""
@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/inter-latin-ext-wght-normal.woff2) format("woff2-variations");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/inter-greek-wght-normal.woff2) format("woff2-variations");unicode-range:U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF}
@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/inter-latin-wght-normal.woff2) format("woff2-variations");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Inter";font-style:italic;font-weight:100 900;font-display:swap;src:url(fonts/inter-latin-wght-italic.woff2) format("woff2-variations");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Bricolage Grotesque";font-style:normal;font-weight:200 800;font-display:swap;src:url(fonts/bricolage-grotesque-latin-ext-opsz-normal.woff2) format("woff2-variations");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:"Bricolage Grotesque";font-style:normal;font-weight:200 800;font-display:swap;src:url(fonts/bricolage-grotesque-latin-opsz-normal.woff2) format("woff2-variations");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
:root{color-scheme:light dark;
/* Thème carbone et blanc. Noir carbone #1F1F1E et gris neutres de la palette de marque SELENE (selene-web, brand.json) ;
   la couleur est réservée aux votes (Likert) et aux verdicts. */
--page:light-dark(#D4D4D4,#0A0A0A);--paper:light-dark(#E5E5E5,#141414);--card:light-dark(#FFFFFF,#1F1F1E);--soft:light-dark(#F5F5F5,#2B2B2A);--soft2:light-dark(#EFEFEF,#333333);
--ink:light-dark(#141414,#F5F5F5);--ink2:light-dark(#333333,#E5E5E5);--mute:light-dark(#666666,#B0B0B0);--hair:light-dark(#E5E5E5,#3D3D3C);--rule:light-dark(#B0B0B0,#666666);
--chrome:#1F1F1E;--onc:#FFFFFF;--onc2:#B8B8B8;--accent:#FFFFFF;--hbar:light-dark(#1F1F1E,#333333);--primary:light-dark(#1F1F1E,#F5F5F5);
--debate:light-dark(#8B4BD3,#A673E0);--debate-fg:light-dark(#622C9E,#C29CEC);
--adopt:light-dark(#285786,#4794DF);--adopt-fg:light-dark(#285786,#87B1DA);
--reject:#D97858;--reject-fg:light-dark(#861D14,#F5A69F);
--indiff:light-dark(#E3DEDE,#6A5A5A);--unsure:light-dark(#666666,#C9C9C9);--dot:light-dark(#666666,#C9C9C9);
--okc:light-dark(#4E8566,#74D69F);--koc:light-dark(#B82010,#F5A69F);
--lk1:#D97858;--lk2:#FFA67C;--lk3:light-dark(#E3DEDE,#8A8282);--lk4:#4794DF;--lk5:light-dark(#285786,#4A6EC0);
--b-dem:light-dark(#1F1F1E,#F5F5F5);--b-num:light-dark(#666666,#B0B0B0);--b-cho:light-dark(#333333,#E5E5E5);--b-hyp:light-dark(#333333,#E5E5E5);
--code:light-dark(#F5F5F5,#141414);--figbg:#fff;--disp:"Bricolage Grotesque","Inter",system-ui,sans-serif}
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
 display:grid;grid-template-rows:240px 930px 1330px 1205px 364px;gap:34px;padding:0 56px;box-shadow:0 2px 12px rgba(0,0,0,.18)}
.tband{margin:0 -56px;background:var(--chrome);color:var(--onc);display:grid;grid-template-columns:1fr auto;gap:70px;align-items:center;padding:0 80px;overflow:hidden}
.kick{margin:0 0 6px;font-size:29px;line-height:1.2;color:var(--onc2);font-weight:500;letter-spacing:.01em;white-space:nowrap}
.kick b{font-family:var(--disp);font-weight:800;font-size:36px;letter-spacing:.14em;color:#fff;margin-right:12px}
.kick b::after{content:"·";color:var(--onc2);margin-left:12px;letter-spacing:0}
.kick em{font-style:normal;font-weight:800;color:var(--accent)}
.tband h1{margin:0;font-family:var(--disp);font-size:134px;line-height:1;letter-spacing:-.02em;font-weight:800}
.tband .sub{margin:12px 0 0;font-family:var(--disp);font-size:37px;line-height:1.25;font-weight:400;color:var(--onc2)}
.tband .sub b{color:#fff;font-weight:700}
.tmeta{display:flex;align-items:center;gap:44px;text-align:right;color:var(--onc2)}
.who{display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.who .lbl{font-size:24px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--onc2);line-height:1}
.who .names{margin:0;font-family:var(--disp);font-size:42px;font-weight:600;line-height:1.2;color:#fff;letter-spacing:-.005em}
.who .names i{font-style:normal;color:var(--onc2);margin:0 .45em;font-weight:400}
.who .ev{display:flex;align-items:center;gap:22px;font-size:27px;line-height:1.2;color:var(--onc2);margin-top:6px}
.tmeta .rule{width:2px;align-self:stretch;margin:36px 0;background:rgba(255,255,255,.22)}
.adopt-logo{display:block;height:300px;width:auto;margin:-24px -150px -36px -70px}
.draft{display:inline-block;padding:4px 16px;border:3px dashed var(--accent);color:var(--accent);border-radius:8px;font-weight:700;font-size:28px}
.row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:36px;min-height:0}
.blk{background:var(--card);display:flex;flex-direction:column;min-height:0;overflow:hidden;border-radius:22px}
.blk>h2{margin:0;background:var(--hbar);color:var(--onc);font-family:var(--disp);font-size:46px;line-height:1.1;font-weight:700;letter-spacing:-.01em;padding:12px 28px 12px 18px;display:flex;align-items:center;gap:18px;flex:none}
.blk>h2 .n{font-weight:800;font-size:40px;line-height:1;color:var(--chrome);background:var(--accent);border-radius:12px;min-width:56px;height:56px;display:inline-flex;align-items:center;justify-content:center;flex:none}
.bd{padding:16px 26px 16px;display:flex;flex-direction:column;gap:9px;min-height:0;flex:1}
.bd>*{margin:0;flex-shrink:0}
.s2{grid-column:span 2}.s3{grid-column:span 3}
p{margin:0}
.sm{font-size:29px;line-height:1.36}
.xs{font-size:26px;line-height:1.32}
.md{font-size:33px;line-height:1.36}
table.cmp{border-collapse:collapse;width:100%}
table.cmp th{text-align:left;font-weight:700;font-size:25px;color:var(--mute);border-bottom:4px solid var(--primary);padding:4px 8px}
table.cmp td{padding:8px 8px;border-bottom:2px solid var(--hair);vertical-align:top;line-height:1.25}
table.cmp tr.sel td{background:var(--soft);border-bottom-color:var(--primary)}
.mute{color:var(--mute)}
b,strong{font-weight:700}
code,.mono{font-family:"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace;font-size:.84em}
.v{font-style:italic;font-family:"STIX Two Text","Cambria Math","Times New Roman",serif;font-size:1.1em}
sub,sup{font-size:.66em;line-height:0}
.eq{background:var(--soft);border-left:8px solid var(--ink);padding:12px 22px;font-family:"STIX Two Text","Cambria Math","Times New Roman",serif;font-size:50px;line-height:1.25;letter-spacing:.01em;white-space:nowrap}
.eq.big{font-size:56px;border-left-color:var(--primary)}
.eq.mid{font-size:40px}
.eq small{font:500 28px Inter,sans-serif;color:var(--mute);letter-spacing:0}
.b{display:inline-block;font:700 21px/1 Inter,sans-serif;padding:5px 10px 4px;border-radius:6px;vertical-align:4px;white-space:nowrap;margin-left:6px}
.b.dem{background:var(--b-dem);color:var(--card)}
.b.num{background:var(--b-num);color:var(--card)}
.b.cho{border:2.5px solid var(--b-cho);color:var(--b-cho);padding:3px 8px 2px}
.b.hyp{border:2.5px dashed var(--b-hyp);color:var(--b-hyp);padding:3px 8px 2px}
.b.pro{border:2.5px solid var(--mute);color:var(--mute);padding:3px 8px 2px}
figure{margin:0;background:var(--figbg);border:1px solid var(--hair);flex:none;border-radius:12px;overflow:hidden}
figure img{display:block;width:100%;height:auto}
.hero svg{width:100%;height:auto;display:block;background:var(--card)}
.hero svg text{stroke:none;fill:var(--ink)}
.tk{font:800 56px Inter,sans-serif}.trg{font:700 38px Inter,sans-serif}.ts{font:500 28px Inter,sans-serif}.tx{font:500 28px Inter,sans-serif}
.tl{font:700 32px Inter,sans-serif}.tc{font:600 28px Inter,sans-serif}.tr{font:700 34px Inter,sans-serif}
.hero svg text.tu{font:700 32px Inter,sans-serif;fill:var(--unsure);paint-order:stroke;stroke:var(--card);stroke-width:10px;stroke-linejoin:round}
.pseudo{background:var(--code);border:1px solid var(--hair);padding:12px 18px;font-family:"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace;font-size:28px;line-height:1.42;white-space:pre-wrap;overflow-wrap:anywhere}
.pseudo .k{font-weight:700}.pseudo .c{color:var(--mute)}
.pseudo.rule{margin:0 18px;font-size:31px;white-space:pre;line-height:1.5}
.pseudo.snip{font-size:27px;white-space:pre-wrap}
ol.prior{margin:0;padding:0;list-style:none;counter-reset:p;display:flex;flex-direction:column;gap:14px}
ol.prior li{counter-increment:p;display:grid;grid-template-columns:62px 1fr;gap:6px 14px;align-items:start}
ol.prior li::before{content:counter(p);font:800 40px/1 Inter,sans-serif;background:var(--chrome);color:#fff;width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center}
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
.pipe{display:flex;flex-direction:column;gap:7px}
.st{display:grid;grid-template-columns:54px 1fr;gap:4px 14px;align-items:center;background:var(--soft);padding:5px 12px;border-radius:12px}
.st i{font:800 34px/1 Inter,sans-serif;font-style:normal;background:var(--hbar);color:#fff;width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.st b{font-size:31px;line-height:1.1;display:block}
.st code{font-size:28px;display:block;overflow-wrap:anywhere}
.bband{margin:0 -56px;background:var(--chrome);color:var(--onc);display:grid;grid-template-columns:minmax(0,1.42fr) auto minmax(0,1fr) auto;grid-template-rows:minmax(0,1fr) auto;gap:10px 56px;padding:24px 80px 22px;min-height:0;overflow:hidden}
.takes{display:grid;grid-template-columns:1fr 1fr;gap:12px 40px;align-content:space-between}
.take .k{font-family:var(--disp);font-size:44px;font-weight:800;line-height:1.05;letter-spacing:-.02em;margin-bottom:3px;color:#fff}
.take p{font-size:27.5px;line-height:1.28;color:var(--onc2)}
.oss{display:flex;flex-direction:column;justify-content:space-between;gap:10px}
.oss-top{display:flex;gap:44px}
.oss-i{display:flex;align-items:center;gap:18px}
.oss-i .ic{flex:none;width:68px;height:68px;border-radius:14px;background:#fff;color:var(--chrome);display:flex;align-items:center;justify-content:center}
.oss-i .ic svg{width:44px;height:44px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.oss-i b{display:block;font-family:var(--disp);font-size:40px;line-height:1.05;font-weight:800;letter-spacing:-.01em;color:#fff}
.oss-i small{display:block;font-size:23px;line-height:1.2;color:var(--onc2);margin-top:3px}
.oss-i.cmd small{margin:0 0 4px}
.oss-i.cmd code{display:inline-block;background:#fff;color:var(--chrome);font-size:29px;font-weight:500;line-height:1;padding:9px 18px 8px;border-radius:10px;white-space:nowrap}
.oss-i.cmd code i{font-style:normal;color:#8A8A8A;margin-right:.6em;user-select:none}
.refs{font-size:20.5px;line-height:1.22;columns:2;column-gap:28px;color:var(--onc2)}
.refs h3{column-span:all;margin:0 0 4px;font-size:25px;line-height:1.2;color:#fff}
.refs p{margin:0 0 4px;break-inside:avoid}
.logos{grid-column:4;grid-row:1/3;align-self:stretch;display:flex;align-items:center;gap:64px}
.logos img{display:block;height:100%;width:auto;flex:none}
.foot{grid-column:1/4;font-size:21px;line-height:1.2;color:var(--onc2);display:flex;justify-content:space-between;gap:20px}
.foot b{color:#fff}
@font-face{font-family:"LM Math";src:url("fonts/latinmodern-math.otf") format("opentype")}
math{font-family:"LM Math","Latin Modern Math","STIX Two Math","Cambria Math",serif;font-size:1.08em}
.two{display:grid;grid-template-columns:1fr 1fr;gap:34px}
.two>div{display:flex;flex-direction:column;gap:12px}
.eqb{background:var(--soft);border-left:8px solid var(--rule);padding:0 18px;font-size:32px;overflow:hidden;border-radius:0 12px 12px 0}
.eqb.hl{border-left-color:var(--primary);background:var(--soft2)}
.eqb.c{text-align:center;border-left:none}
.eqb math[display=block]{margin:4px 0}
table.fm{border-collapse:collapse;width:100%;font-size:30px}
table.fm math{math-style:normal}
table.fm caption{text-align:left;font-size:33px;padding-bottom:4px}
table.fm td,table.fm th{padding:6px 10px;border-bottom:2px solid var(--hair);vertical-align:middle;text-align:left}
table.fm th{color:var(--mute);font-size:26px;border-bottom:4px solid var(--primary)}
table.why td{vertical-align:top}
table.why .ok::before,table.why .ko::before{margin-right:.35em}
ul.pl{margin:0;padding-left:1.1em;display:flex;flex-direction:column;gap:6px}
.st .f{font-size:30px;margin-top:2px}
.st .exv{font:500 25px "JetBrains Mono",ui-monospace,monospace;color:var(--mute);margin-top:2px}
.blk.empty .bd{background:repeating-linear-gradient(135deg,var(--card) 0 22px,var(--soft) 22px 44px)}
.thesis{font-family:var(--disp);font-size:43px;line-height:1.2;font-weight:700;letter-spacing:-.005em;background:var(--soft2);border-left:12px solid var(--primary);padding:10px 24px;border-radius:0 14px 14px 0}
.thesis span{font-weight:400}
.mcp .two{grid-template-columns:1.5fr 1fr;flex:1;min-height:0}
.mcp .two>div{gap:18px}
.mcp table.cmp{font-size:31px}
.mcp table.cmp td:first-child{white-space:nowrap}
figure.dg{background:none;border:0}
figure.dg svg{width:100%;height:auto;display:block}
figure.dg svg text{fill:var(--ink);stroke:none}
figure.dg figcaption{font-size:26px;line-height:1.32;color:var(--mute);margin-top:2px}
.gm{font:500 25px "JetBrains Mono",ui-monospace,Menlo,Consolas,monospace}
.gk{font-family:var(--disp);font-weight:800;font-size:46px}
.gb{font-family:var(--disp);font-weight:700;font-size:42px}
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
  <span><b>Le triangle des verdicts</b> · poster A0 paysage, 1189 × 841 mm · brouillon du 4 déc. 2026</span>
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
    <p class="sub">De l’histogramme de votes à la décision, calcul par calcul : <b>transport optimal</b> · <b>quatre mesures de dissensus</b> · <b>géométrie des domaines</b> · <b>redressement</b> · <b>trois disques, deux rayons réglés par budgets</b></p>
  </div>
  <div class="tmeta">
    <div class="who">
      <span class="lbl">Participants</span>
      <p class="names">Baptiste Vallée<i>·</i>Valentin Potié<i>·</i>Alexandre Noël</p>
      <p class="names">Basile Plus<i>·</i>Yanis Gomes</p>
      <div class="ev"><span class="draft">Proposition, pas une décision actée</span><span>Adopt AI Hackathons 2026, Grand Palais, Paris</span></div>
    </div>
    <span class="rule"></span>
    <img class="adopt-logo" src="assets/logos/adopt-ai-on-dark.png" alt="Logo Adopt AI">
  </div>
</header>

{{ROWS}}
<!-- ============================ BANDEAU BAS ============================ -->
<footer class="bband">
  <div class="takes">
    <div class="take"><div class="k">1 cran = 1</div><p>Leik : le coût du transport optimal vers le consensus le plus proche.</p></div>
    <div class="take"><div class="k">4 mesures</div><p>Une seule position, le vote moyen ; le dissensus se choisit.</p></div>
    <div class="take"><div class="k">Tout le triangle</div><p>Un redressement vertical par mesure, purement graphique.</p></div>
    <div class="take"><div class="k">Deux rayons, deux budgets</div><p>N<sub>D</sub> débats et N<sub>A</sub> adoptions fixent r<sub>D</sub> et r<sub>C</sub> ; α en garde-fou.</p></div>
  </div>
  <div class="oss" aria-label="Open source">
    <div class="oss-top">
      <div class="oss-i"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.6 4.5l-3.2 15"/></svg></span><div><b>Open source</b><small>github.com/civiqhub/civiqhub-selene</small></div></div>
      <div class="oss-i"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5v17M7.5 20.5h9M5 6.5h14M5 6.5l-3 7.2a3 3 0 0 0 6 0zM19 6.5l-3 7.2a3 3 0 0 0 6 0z"/></svg></span><div><b>Licence Apache 2.0</b><small>libre d’usage, de modification et de redistribution</small></div></div>
    </div>
    <div class="oss-i cmd"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="4" width="19" height="16" rx="2.5"/><path d="M6.5 9.5l3 2.5-3 2.5M12 15h5"/></svg></span><div><small>Le moteur, en bibliothèque Python</small><code><i>$</i>pip install civiqhub-selene</code></div></div>
    <div class="oss-i cmd"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l8 4.4v9.6l-8 4.4-8-4.4V7.2zM4 7.2l8 4.5 8-4.5M12 11.7v9.5M8 5l8 4.5"/></svg></span><div><small>Le serveur MCP, en image Docker open source</small><code><i>$</i>docker run -p 127.0.0.1:8765:8765 ghcr.io/civiqhub/selene-mcp</code></div></div>
  </div>
  <div class="refs">
    <h3>Références (toutes vérifiées en ligne)</h3>
    <p>Balinski M., Laraki R. (2007). <i>PNAS</i> 104(21), 8720–8725.</p>
    <p>Leik R. K. (1966). <i>Pac. Sociol. Rev.</i> 9(2), 85–90.</p>
    <p>Peyré G., Cuturi M. (2019). <i>Found. Trends ML</i> 11(5–6), 355–607.</p>
    <p>Small C. et al. (2021). Polis. <i>Recerca</i> 26(2), 1–26.</p>
    <p>Tastle W. J., Wierman M. J. (2007). <i>Int. J. Approx. Reason.</i> 45(3), 531–545.</p>
    <p>Vallender S. S. (1974). <i>Theory Probab. Appl.</i> 18(4), 784–786.</p>
    <p>van der Eijk C. (2001). <i>Qual. Quant.</i> 35(3), 325–341.</p>
    <p>Yitzhaki S. (2003). <i>Metron</i> 61(2), 285–316.</p>
  </div>
  <div class="logos" aria-label="Institutions">
    <img src="assets/logos/polytechnique-white.png" alt="École polytechnique, Université Paris-Saclay">
    <img src="assets/logos/hec-paris-white.png" alt="HEC Paris">
    <img src="assets/logos/ens-paris-saclay-white.png" alt="École normale supérieure Paris-Saclay">
    <img src="assets/logos/mva-white.png" alt="Master Mathématiques, Vision, Apprentissage (MVA)">
  </div>
  <div class="foot"><span><b>Brouillon, proposition du 4 déc. 2026.</b> Données synthétiques uniquement, aucune appartenance individuelle. Dossier mathématique, scripts et graine 20261203 dans <code>verdicts/</code>.</span><span>SELENE · Semantic and Entropic Likert Embeddings across a Network of Entities</span></div>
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
    html = HEAD + BODY.replace("{{ROWS}}", sections.rows()) + "\n</body>\n</html>\n"
    out = os.path.join(os.path.dirname(HERE), "poster.html")
    open(out, "w").write(html)
    print("écrit", out, len(html))


if __name__ == "__main__":
    main()
