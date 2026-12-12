from collections import deque
from itertools import pairwise


def run(program, acc):
    for (f, f_desc), (g, g_desc), (cond, cond_desc) in program:
        print(f"{acc=},{f_desc},{g_desc}, {cond_desc}", cond(acc), f(acc))
        if cond(acc):
            acc = f(acc)
    print(f"{acc=}")
    return acc


def old_reduce_ops(program):
    reduced = program

    while True:
        not_reduced = reduced.copy()
        reduced = []
        done = True
        for op1, op2 in pairwise(not_reduced):
            (f1, f1_), (g1, g1_), (cond1, cond1_) = op1
            (f2, f2_), (g2, g2_), (cond2, cond2_) = op2
            if cond1_ == "True" and cond2_ == "True":
                done = False
                f = lambda x: f2(f1(x))
                f_ = f"{f1_},{f2_}"
                g = lambda y: g1(g2(y))
                g_ = f"{g1_},{g2_}"
                cond = lambda x: True
                reduced.append(((f, f_), (g, g_), (cond, "True")))
            else:
                reduced.append(op1)
                reduced.append(op2)
        if done:
            break
    return reduced


def reduce_ops(program):
    reduced = []
    Q = None
    for op in program:
        (f, f_), (g, g_), (cond, cond_) = op
        if cond_ == "True":
            tokens_f = f_.split(",")
            a2 = int(tokens_f[-2])
            b2 = int(tokens_f[-1])
            if Q:
                a1, b1 = Q
                a = a1 * a2
                b = a2 * b1 + b2
                Q = (a, b)
            else:
                Q = (a2, b2)
        else:
            if Q:
                a, b = Q
                assert abs(a) == 1
                # y = ax + b
                # x = (y - b) / a
                f = (lambda x, a=a, b=b: a * x + b, "y={a}x+{b},{a},{b}")
                g = (lambda y, a=a, b=b: a * (y - b), "x={a}y-{a}*{b},{a},{-a*b}")
                cond = (lambda x: True, "True")
                reduced.append((f, g, cond))
                Q = None
            reduced.append(op)
    return reduced


def main(input):

    with open(input) as f:
        program = []
        for l in f:
            tokens = l.strip().split()
            print(tokens)
            if tokens[-4] == "if":
                if tokens[-2] == "<":
                    v = int(tokens[-1])
                    cond = (lambda acc, v=v: acc < v, f"x < {v}")
                elif tokens[-2] == ">":
                    v = int(tokens[-1])
                    cond = (lambda acc, v=v: acc > v, f"x > {v}")
                else:
                    assert False
            else:
                cond = (lambda acc: True, "True")

            if tokens[2] == "acc":
                v = int(tokens[4])
                f = (lambda x, v=v: x + v, f"y = x + {v},1,{v}")
                g = (lambda y, v=v: y - v, f"x = y - {v},1,{-v}")
            elif tokens[4] == "acc":
                v = int(tokens[2])
                f = (lambda x, v=v: v - x, f"{v} - x,-1,{v}")
                g = (lambda y, v=v: v - y, f"{v} - y,-1,{v}")
            else:
                assert False

            program.append((f, g, cond))

    """
    acc = 2026
    for (f, f_desc), (g, g_desc), (cond, cond_desc) in program:
        print(f"{acc=},{f_desc},{cond_desc}", cond(acc), f(acc))
        if cond(acc):
            acc = f(acc)
        print(acc)
    return
    run(program, 415)
    return
    """

    def back(node):
        while node:
            y, i, parent = node
            print(f"back:{y=},{i=}", f"{parent[:-1]=}" if parent else "")
            node = parent

    N = len(program)
    print(f"{N=}")

    """
    program = reduce_ops(program)
    N = len(program)
    for i, o in enumerate(program):
        print(f"{i}: {o}")
    print(f"reduced to {N=}")
    """

    root = (2026, N-1, None)
    count_only = True
    if count_only:
        locs = 0
    else:
        locs = set()
    Q = deque([root])
    visited = set()
    while Q:
        u = Q.popleft()
        y, i, parent = u
        _, (g, _g), (cond, _cond) = program[i]
        print(f"Q:u:{y=},{i=},{_g=},{_cond=}")

        visited.add((y, i))

        if i == 0:
            if count_only:
                locs += 1
                if _cond != "True":
                    locs += 1
                print(f"{len(Q)=}, {locs=}")
            else:
                print(f"{len(Q)=}, found {y=}")
            """
            back(u)
            if _cond != "True":
                really = run(program, g(y))
                print(f"{_cond=}! {g(y)=}, {really=}")
                assert really == 2026
                locs.add(g(y))
            """
            continue

        x = g(y)
        if _cond == "True":
            if (x, i - 1) not in visited:
                Q.appendleft((x, i - 1, u))
        else:
            cond_x = cond(x)
            cond_y = cond(y)
            if cond_x and cond_y:
                if (x, i - 1) not in visited:
                    Q.appendleft((x, i - 1, u))
            elif cond_x and not cond_y:
                if (x, i - 1) not in visited:
                    Q.appendleft((x, i - 1, u))
                if (y, i - 1) not in visited:
                    Q.appendleft((y, i - 1, u))
            elif not cond_x and cond_y:
                continue
            elif not cond_x and not cond_y:
                if (y, i - 1) not in visited:
                    Q.appendleft((y, i - 1, u))

    if count_only:
        print(locs)
    else:
        print(sorted(locs))
        locs = list(locs)
        print(len(locs))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
