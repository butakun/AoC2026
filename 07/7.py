import numpy as np
from collections import defaultdict


def main(input):
    with open(input) as f:
        coords = {}
        Q = [l for l in f]
        while Q:
            l = Q.pop(0)
            #print(f"processing {l}")
            mark, tokens = l.split("is")
            mark = mark.strip()
            tokens = [t.strip() for t in tokens.split()]
            if tokens[0] == "at":
                x, y = [int(t) for t in tokens[1].split(",")]
                coords[mark] = np.array([x, y], dtype=np.int64)
            elif tokens[0] == "between":
                assert tokens[2] == "and"
                mark1 = tokens[1]
                mark2 = tokens[3]
                if mark1 not in coords or mark2 not in coords:
                    Q.append(l)
                    continue

                coords[mark] = ((coords[mark1] + coords[mark2]) / 2).astype(np.int64)
            elif tokens[1] == "from":
                dx, dy = [int(t) for t in tokens[0].split(",")]
                mark2 = tokens[2]
                if mark2 not in coords:
                    Q.append(l)
                    continue
                coords[mark] = coords[mark2] + np.array([dx, dy], dtype=np.int64)
            else:
                raise ValueError(" ".join(tokens))
            print(f"placed {mark} at {coords[mark]}")
            if mark == "SHOVEL":
                break

    for k, v in coords.items():
        print(f"{k}:{v}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
