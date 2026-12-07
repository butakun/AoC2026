import numpy as np
import math
from collections import defaultdict, deque
from dijkstra import PriorityQueue

def make_node(dd):
    if isinstance(dd, list):
        return tuple(sorted(dd))
    else:
        return dd


def connected_components(graph):
    graph_ = graph.copy()
    components = []
    
    while graph_:
        component = set()
        u = next(iter(graph_.keys()))
        Q = deque([u])
        while Q:
            u = Q.popleft()
            print(f"CC:{u=}")
            component.add(u)
            for v in graph_[u]:
                if v not in component:
                    Q.append(v)
        print(f"CC: {component=}")
        components.append(component)

        for u in component:
            graph_.pop(u)
    return components


def main(input):
    with open(input) as f:
        fgraph = open("G.dot", "w")
        print("digraph G {", file=fgraph)
        print("X [style=filled, fillcolor=red];", file=fgraph)
        coords = {}
        R = set()
        G = defaultdict(set)
        for l in f:
            l = l.strip()
            tokens = [l.strip() for l in l.split()]
            mark = tokens[0]
            if tokens[-2] == "at":
                coord = np.array(tokens[-1].split(","), dtype=np.int64)
                coords[mark] = coord
                R.add(mark)
                node = "START"
                G[mark].add(node)

                print(f"{mark} [style=filled];", file=fgraph)
            elif tokens[-2] == "from":
                dep = tokens[-1]
                dist = np.array(tokens[-3].split(","), dtype=np.int64)

                node = make_node([mark, dep])

                G[mark].add(dep)

                print(f"{mark} -> {dep};", file=fgraph)
                print(f"{dep} -> {mark};", file=fgraph)

            elif tokens[-2] == "and":
                assert tokens[-4] == "between"
                deps = [tokens[-3], tokens[-1]]

                node = make_node([deps[0], deps[1]])
                G[mark].add(node)

                print(f"{'_'.join(node)} -> {mark};", file=fgraph)
            else:
                ValueError(l)

        print("}", file=fgraph)

    G = dict(G)

    def duplicates(vv_):
        vv = [v for v in vv_ if isinstance(v, tuple)]
        if len(vv) < 2:
            return None
        assert len(vv) == 2
        vv_list = list(vv)
        vv1, vv2 = set(vv_list[0]), set(vv_list[1])
        v_common = vv1 & vv2
        if not v_common:
            return None
        v_dup_1 = (vv1 - v_common).pop()
        v_dup_2 = (vv2 - v_common).pop()
        v_common = v_common.pop()
        #print(f"{vv1=}, {vv2=}, {v_common=}, {v_dup_1=}, {v_dup_2=}")

        if v_dup_1 < v_dup_2:
            v, v_dup = v_dup_1, v_dup_2
        else:
            v_dup, v = v_dup_1, v_dup_2

        vv1_old = tuple(sorted([v_common, v_dup]))
        vv1_new = tuple(sorted([v_common, v]))
        replace = {v_dup: v, vv1_old: vv1_new}
        return replace

    def find_duplicates_bak(G):
        replacements = {}
        equiv = defaultdict(set)
        for u, vv in G.items():
            print(f"G:{u}: {vv}")

            replace = duplicates(vv)
            if replace is None:
                continue
            replacements.update(replace)

        doublets = defaultdict(set)
        for u, vv in G.items():
            for v in vv:
                if not isinstance(v, tuple):
                    continue
                doublets[v].add(u)

        for u, vv in doublets.items():
            v_new = min(vv)
            print(f"rep:{u=}, {vv=} will be rep'd by {v_new=}")
            for v in vv:
                if v == v_new:
                    continue
                print(f"rep: {v=}->{v_new=}")
                assert v not in replacements
                replacements[v] = v_new

        return replacements

    def duplicates_1(equiv, vv_):
        vv = [set(v) for v in vv_ if isinstance(v, tuple)]
        if len(vv) < 2:
            return None
        v_common = set.intersection(*vv)
        v_equiv = set.union(*vv) - v_common
        print(f"Duplicates1: {v_equiv=}")
        for v in v_equiv:
            equiv[v].update(v_equiv)

    def duplicates_2(equiv, vv_):
        for v in vv_:
            assert not isinstance(v, tuple)
            equiv[v].update(vv_)

    def find_duplicates(G):
        equiv = defaultdict(set)
        for u, vv in G.items():
            print(f"G:{u}: {vv}")
            duplicates_1(equiv, vv)

        Gd = defaultdict(set)
        for u, vv in G.items():
            for v in vv:
                if not isinstance(v, tuple):
                    continue
                Gd[v].add(u)
        for u, vv in Gd.items():
            if len(vv) == 1:
                continue
            duplicates_2(equiv, vv)

        for u, vv in equiv.items():
            print(f"Equiv: {u} -> {vv}")

        components = connected_components(equiv)
        print(f"{components=}")

        replacements = dict()
        for component in components:
            u = min(component)
            for v in component:
                if v == u:
                    continue
                assert v not in replacements
                replacements[v] = u
        return replacements


    def prune(G, replacements):
        Q = deque(G.keys())
        while Q:
            u = Q.popleft()
            if u not in G:
                continue
            if u in replacements:
                u_new = replacements[u]
                vv = G[u]
                vv_new = set()
                for v in vv:
                    if isinstance(v, tuple):
                        v_ = list(v)
                        if v_[0] in replacements:
                            v_[0] = replacements[v[0]]
                        if v_[1] in replacements:
                            v_[1] = replacements[v[1]]
                        if v_[0] == v_[1]:
                            v_ = v_[0]
                        else:
                            v_ = tuple(sorted(v_))
                        vv_new.add(v_)
                    else:
                        if v in replacements:
                            vv_new.add(replacements[v])
                        else:
                            vv_new.add(v)
                if u_new in G:
                    G[u_new].update(vv_new)
                else:
                    G[u_new] = vv_new
                G.pop(u)
            else:
                vv_new = set()
                vv = G[u]
                for v in vv:
                    if isinstance(v, tuple):
                        v_ = list(v)
                        if v_[0] in replacements:
                            v_[0] = replacements[v_[0]]
                        if v_[1] in replacements:
                            v_[1] = replacements[v_[1]]
                        if v_[0] == v_[1]:
                            v_ = v_[0]
                        else:
                            v_ = tuple(sorted(v_))
                        vv_new.add(v_)
                    else:
                        if v in replacements:
                            vv_new.add(replacements[v])
                        else:
                            vv_new.add(v)
                G[u] = vv_new

    target = "X"
    while True:
        replacements = find_duplicates(G)
        for u, u_new in replacements.items():
            print(f"replace: {u}->{u_new}")

        print(f"PRUNING: {len(replacements)=}")
        if not replacements:
            break
        if target in replacements:
            target = replacements[target]

        prune(G, replacements)
        print(f"PRUNED: {target=}")
        for u, vv in G.items():
            print(f"G:{u}: {vv}")
        break

    dump(G, R, target, True, "G2.dot")


def dump(G, R, target, include_partial_edge, path):
    fgraph = open(path, "w")
    print("digraph G {", file=fgraph)
    print(f"{target} [style=filled, fillcolor=red];", file=fgraph)
    Gd = set()
    for u, vv in G.items():
        doublet = isinstance(u, tuple)
        if doublet:
            ulabel = "_".join(u)
            Gd.add(u)
        else:
            ulabel = u
        if u in R:
            print(f"{ulabel} [style=filled];", file=fgraph)
        for v in vv:
            if v == "START":
                continue
            if isinstance(v, tuple):
                vlabel = "_".join(v)
                Gd.add(v)
            else:
                vlabel = v
            print(f"{ulabel} -> {vlabel};", file=fgraph)
    if include_partial_edge:
        for u in Gd:
            ulabel = "_".join(u)
            print(f"{u[0]} -> {ulabel} [style=dashed];", file=fgraph)
            print(f"{u[1]} -> {ulabel} [style=dashed];", file=fgraph)
    print("}", file=fgraph)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    args = parser.parse_args()
    main(args.input)
