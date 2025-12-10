import networkx as nx

def greedy_mec(G):
    # Estrai archi con pesi e normalizza (u<v)
    edges = []
    for u, v, d in G.edges(data=True):
        w = d.get("weight", 0)
        if u < v:
            edges.append((u, v, w))
        else:
            edges.append((v, u, w))

    # Ordina decrescente per peso (una sola volta)
    edges_sorted = sorted(edges, key=lambda x: x[2], reverse=True)

    remaining = set((u, v) for u, v, _ in edges_sorted)  # membership/removal O(1)
    assignment = {}  # (u,v) -> color
    color = 0
    color_max = {}   # color -> max weight in that color

    while remaining:
        used_nodes = set()
        this_matching = []

        for u, v, w in edges_sorted:
            e = (u, v)
            if e not in remaining:
                continue
            if (u not in used_nodes) and (v not in used_nodes):
                this_matching.append((e, w))
                used_nodes.add(u); used_nodes.add(v)

        # assegna colore agli archi del matching corrente
        if not this_matching:
            break  # difesa: non dovremmo arrivarci
        maxw = 0
        for (e, w) in this_matching:
            assignment[e] = color
            remaining.remove(e)
            if w > maxw:
                maxw = w
        color_max[color] = maxw
        color += 1

    total_cost = sum(color_max.values())
    return assignment, total_cost, color

