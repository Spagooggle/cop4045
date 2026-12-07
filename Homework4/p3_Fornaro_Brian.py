# -*- coding: utf-8 -*-
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def image_load(filename):
    img = plt.imread(filename)
    if np.issubdtype(img.dtype, np.floating):
        img = (img * 255).astype(np.uint8)
    return img[:, :, :3]


def convert_bw(img):
    average = np.mean(img, axis=2, keepdims=True).astype(np.uint8)
    return np.broadcast_to(average, img.shape).copy()


def image_gen(filename, steps=30):
    img = image_load(filename)
    bw = convert_bw(img)
    color = img.astype(float)
    change = bw.astype(float) - color
    svalues = np.hstack([np.linspace(0, 1, steps),
                         np.linspace(1, 0, steps)])

    while True:
        for s in svalues:
            yield np.uint8(color + change * s)


def main():
    filename = Path(__file__).with_name("florida-keys-800-480.jpg")
    fig = plt.figure()
    im = plt.imshow(image_load(filename), interpolation="none", animated=True)
    imggen = image_gen(filename, steps=30)

    def updatefig(*args):
        im.set_array(next(imggen))
        return (im,)

    ani = animation.FuncAnimation(fig, updatefig, interval=60,
                                  blit=False, cache_frame_data=False)
    plt.title("Color to B/W")
    plt.show()


if __name__ == "__main__":
    main()