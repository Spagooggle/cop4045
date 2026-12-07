# -*- coding: utf-8 -*-
from pathlib import Path

import numpy as np

from image_blur import image_load, image_save, img_blur


def img_miniature(img, levels=(31, 21, 11, 7, 3, 1, 1, 3, 7, 11, 21, 31)):
    result = img.copy()
    height, width = img.shape[:2]
    pad = max(levels) // 2
    padded = np.pad(img, ((pad, pad), (pad, pad), (0, 0)), mode="edge")

    for i, size in enumerate(levels):
        start = i * height // len(levels)
        end = (i + 1) * height // len(levels)

        if size == 1 or start == end:
            continue

        radius = size // 2
        section = padded[start + pad - radius:end + pad + radius,
                         pad - radius:pad + width + radius]
        blurred = img_blur(section, np.ones((size, size)))
        result[start:end] = blurred[radius:radius + end - start,
                                    radius:radius + width]

    return result


def main():
    folder = Path(__file__).parent
    filename = folder / "florida-keys-800-480.jpg"
    img = image_load(filename)
    result = img_miniature(img)
    output = folder / "florida-keys-miniature.png"
    image_save(output, result)
    print("Saved:", output)


if __name__ == "__main__":
    main()