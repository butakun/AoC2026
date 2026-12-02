from collections import defaultdict


def distance(instructions, steps):
    current = "r"
    distance = 0
    for i in instructions:
        distance += steps[current][i]
        current = i
    return distance


def main(instructions):

    colors = "roygbv"
    farthest = colors[0] + colors[-1:0:-1]  # "rvbgyo"

    colors2 = colors + colors
    steps = defaultdict(dict)
    for i, c1 in enumerate(colors):
        for c2 in colors:
            d = colors2[i+1:].index(c2) + 1
            steps[c1][c2] = d
    steps = dict(steps)

    print(distance(instructions, steps), instructions)

    best = ""
    for char in farthest:
        count = instructions.count(char)
        best += char * count
    print(distance(best, steps), best)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    if args.input.endswith(".txt"):
        instructions = open(args.input).readline().strip()
    else:
        instructions = args.input
    main(instructions)
