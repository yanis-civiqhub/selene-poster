"""Logos des institutions du pied de page : rognés à leur encre et détourés (blanc → transparent),
pour flotter sans encadré et à hauteur égale, plus une version blanche (`*-white.png`) pour le pied carbone.
Idempotent : relancer ne change rien.
Usage : python trim_logos.py"""
import os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LOGOS = os.path.join(os.path.dirname(HERE), "assets", "logos")
NAMES = ["polytechnique", "hec-paris", "ens-paris-saclay", "mva"]


def unwhite(im):
    """Retire le fond (blanc ou presque) : alpha = part d'encre, couleur dé-prémultipliée, anticrénelage conservé."""
    a = np.asarray(im.convert("RGBA")).astype(float) / 255
    rgb, alpha0 = a[..., :3], a[..., 3]
    if alpha0.min() < 1:                                    # déjà détouré
        return im.convert("RGBA")
    bg = np.median(np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]]), axis=0)   # fond lu sur le bord
    n = np.clip(rgb / bg, 0, 1)
    alpha = 1 - n.min(-1)
    alpha[alpha < .03] = 0
    col = np.where(alpha[..., None] > 0, (n - (1 - alpha[..., None])) / np.maximum(alpha[..., None], 1e-6), 0)
    out = np.dstack([np.clip(col, 0, 1), alpha])
    return Image.fromarray((out * 255).round().astype("uint8"), "RGBA")


def main():
    for n in NAMES:
        path = os.path.join(LOGOS, n + ".png")
        im = unwhite(Image.open(path))
        box = im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()
        im = im.crop(box)
        im.save(path, optimize=True)
        a = im.getchannel("A")                              # version blanche : la silhouette, pour un fond carbone
        Image.merge("RGBA", (a.point(lambda v: 255),) * 3 + (a,)).save(os.path.join(LOGOS, n + "-white.png"), optimize=True)
        print(n, im.size, f"rapport {im.width / im.height:.3f}")


if __name__ == "__main__":
    main()
