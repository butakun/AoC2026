import numpy as np


def main(input):

    with open(input) as f:
        forest = [[r == "#" for r in row.strip()] for row in f]
        forest = np.array(forest)

    idim, jdim = forest.shape

    count = 0
    for i1 in range(idim):
        for j1 in range(jdim):
            if not forest[i1, j1]:
                continue
            for i2 in range(i1+1, idim):
                if not forest[i2, j1]:
                    continue
                d = i2 - i1
                j2 = j1 + d
                if j2 >= jdim:
                    continue
                if not forest[i1, j2]:
                    continue
                if not forest[i2, j2]:
                    continue
                # found it
                print(f"{i1},{j1} - {i2},{j2}")
                count += 1
    print(count)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
