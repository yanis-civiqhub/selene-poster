"""Prepare the Adopt AI visual for the dark title band of the poster.

Input   figures/logos/adopt-ai-source.png   the image supplied by the team: the neon
        "AI" and the white "Adopt AI" wordmark on a purple gradient (582 x 357 px).
Output  figures/logos/adopt-ai-on-dark.png  the same drawing, background removed, on a
        transparent background, so that it sits directly on the band.

Method: the background is estimated row by row from the two side strips of the image
(it is a vertical gradient). Each pixel is then unmixed from that background: its
opacity is the smallest one that explains its colour, and its colour is what remains.
A soft window fades the four borders so that no edge of the original rectangle shows.
The shapes and the colours of the drawing are not changed.

Run from the root of the repository:  python figures/logos/make_adopt_ai_logo.py
"""

import pathlib

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
UPSCALE = 3            # Lanczos, for smoother edges in print
STRIP = 0.07           # share of the width read on each side for the background
FLOOR = 0.05           # opacity below this is treated as background
FADE = {"left": 0.13, "right": 0.13, "top": 0.08, "bottom": 0.13}


def smoothstep(x: np.ndarray) -> np.ndarray:
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)


def main() -> None:
    source = Image.open(HERE / "adopt-ai-source.png").convert("RGB")
    source = source.resize((source.width * UPSCALE, source.height * UPSCALE), Image.LANCZOS)
    pixels = np.asarray(source).astype(float)
    height, width, _ = pixels.shape

    strip = max(4, int(width * STRIP))
    sides = np.concatenate([pixels[:, :strip], pixels[:, -strip:]], axis=1)
    background = np.median(sides, axis=1)                       # (height, 3)
    kernel = np.ones(9 * UPSCALE) / (9 * UPSCALE)               # smooth along the rows
    padded = np.pad(background, ((kernel.size // 2,) * 2, (0, 0)), mode="edge")
    background = np.stack(
        [np.convolve(padded[:, c], kernel, mode="valid")[:height] for c in range(3)], axis=1
    )[:, np.newaxis, :]

    opacity = np.clip(((pixels - background) / (255.0 - background)).max(axis=2), 0.0, 1.0)
    safe = np.maximum(opacity, 1e-6)[..., np.newaxis]
    colour = np.clip((pixels - (1.0 - safe) * background) / safe, 0.0, 255.0)

    alpha = np.clip((opacity - FLOOR) / (1.0 - FLOOR), 0.0, 1.0)
    x = np.linspace(0.0, 1.0, width)[np.newaxis, :]
    y = np.linspace(0.0, 1.0, height)[:, np.newaxis]
    window = (
        smoothstep(x / FADE["left"]) * smoothstep((1.0 - x) / FADE["right"])
        * smoothstep(y / FADE["top"]) * smoothstep((1.0 - y) / FADE["bottom"])
    )
    alpha = alpha * window

    rgba = np.dstack([colour, alpha * 255.0]).round().astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(HERE / "adopt-ai-on-dark.png", optimize=True)


if __name__ == "__main__":
    main()
