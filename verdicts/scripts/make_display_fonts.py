"""Instancie Bricolage Grotesque (variable, woff2 de verdicts/fonts/) en deux TTF statiques pour matplotlib :
gras (700) et très gras (800), corps optique 36 (celui des titres du poster), sous les familles
« Bricolage Poster Bold » et « Bricolage Poster ExtraBold » (poids 400 déclaré : le poids est dans le fichier). Dépendances : fonttools, brotli."""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")
SRC = os.path.join(FONTS, "bricolage-grotesque-latin-opsz-normal.woff2")


def main():
    os.makedirs(os.path.join(FONTS, "ttf"), exist_ok=True)
    for name, w in (("Bold", 700), ("ExtraBold", 800)):
        f = TTFont(SRC)
        f.flavor = None
        inst = instancer.instantiateVariableFont(f, {"wght": w, "opsz": 36})
        fam = f"Bricolage Poster {name}"
        for rec in inst["name"].names:
            if rec.nameID in (1, 16):
                rec.string = fam
            elif rec.nameID in (2, 17):
                rec.string = "Regular"
            elif rec.nameID == 4:
                rec.string = fam
            elif rec.nameID == 6:
                rec.string = fam.replace(" ", "") + "-Regular"
        inst["OS/2"].usWeightClass = 400
        out = os.path.join(FONTS, "ttf", f"BricolageGrotesque-{name}-opsz36.ttf")
        inst.save(out)
        print("écrit", out)


if __name__ == "__main__":
    main()
