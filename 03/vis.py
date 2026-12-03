import argparse
import cv2
import numpy as np
from Day3_2 import read, main


class Callback:
    def __init__(self, forest, outpath, fps=30):
        L = 512
        idim, jdim = forest.shape
        assert idim == jdim
        self.scale = L / idim

        bg = np.full((L, L, 3), 0)
        for i, j in zip(*np.where(forest)):
            x = int(j * self.scale)
            y = int(i * self.scale)
            bg[y, x, :] = 128

        self.bg = bg.astype(np.uint8)

        fourcc = cv2.VideoWriter_fourcc(*"vp09")
        self.writer = cv2.VideoWriter(outpath, fourcc, fps, (L, L))

    def __call__(self, pts):
        print(pts)
        frame = self.bg.copy()

        pp = [[p[1], p[0]] for p in pts]
        pp = np.array([pp[0], pp[1], pp[3], pp[2]]) * self.scale
        pp = pp.reshape((-1, 1, 2)).astype(np.int32)
        frame = cv2.polylines(frame, [pp], True, (255, 255, 255))

        self.writer.write(frame)


def vis_main(path, fps):
    forest = read(path)

    callback = Callback(forest, "vis.webm", fps=fps)
    main(forest, callback)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("--fps", type=int, default=60)
    args = parser.parse_args()
    vis_main(args.input, args.fps)
