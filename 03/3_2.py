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
            for itr in range(i1, idim):
                for jtr in range(j1+1, jdim):
                    if not forest[itr, jtr]:
                        continue
                    di = itr - i1
                    dj = jtr - j1
                    ibl = i1 + dj
                    jbl = j1 - di
                    if ibl < 0 or ibl >= idim or jbl < 0 or jbl >= jdim:
                        continue
                    if not forest[ibl, jbl]:
                        continue

                    ibr = ibl + di
                    jbr = jbl + dj
                    if ibr < 0 or ibr >= idim or jbr < 0 or jbr >= jdim:
                        continue
                    if not forest[ibr, jbr]:
                        continue

                    print(f"{i1},{j1} - {itr},{jtr} - {ibl},{jbl} - {ibr},{jbr}")
                    count += 1
    print(count)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
