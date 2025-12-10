import pulp
import networkx as nx

def solver(G):
    """
    Input:
        G = grafo networkx (può essere generale, non necessariamente albero)
            gli archi devono avere un attributo 'weight'
            es: G[u][v]['weight'] = 5

    Ritorna:
        assignment = dict da edge_index -> colore
        total_cost = valore ottimo
    """

    # ---- Step 1: enumeriamo gli archi ----
    edges = []
    for (u, v, data) in G.edges(data=True):
        w = data.get("weight", 1)
        edges.append((u, v, w))

    E = list(range(len(edges)))
    C = list(range(len(edges)))  # upper bound: ogni arco = colore distinto

    # ---- Step 2: costruiamo il modello IP ----
    problem = pulp.LpProblem("WeightedEdgeColoringMatchingStyle", pulp.LpMinimize)

    # x[e][c] ∈ {0,1}
    x = pulp.LpVariable.dicts("x", (E, C), 0, 1, pulp.LpBinary)

    # M[c] ≥ 0
    M = pulp.LpVariable.dicts("M", C, lowBound=0, cat=pulp.LpContinuous)

    # ---- Step 3: ogni arco ha esattamente un colore ----
    for e in E:
        problem += pulp.lpSum([x[e][c] for c in C]) == 1

    # ---- Step 4: calcola archi incidenti ----
    incident = {e: [] for e in E}
    for e in E:
        u1, v1, _ = edges[e]
        for f in E:
            if f <= e:
                continue
            u2, v2, _ = edges[f]
            if u1 in (u2, v2) or v1 in (u2, v2):
                incident[e].append(f)
                incident[f].append(e)

    # ---- Step 5: vincoli di matching (per ogni colore) ----
    for c in C:
        for e in E:
            for f in incident[e]:
                problem += x[e][c] + x[f][c] <= 1

    # ---- Step 6: vincoli max ----
    for c in C:
        for e in E:
            w = edges[e][2]
            problem += M[c] >= w * x[e][c]

    # ---- Step 7: obiettivo ----
    problem += pulp.lpSum([M[c] for c in C])

    # ---- Step 8: solve ----
    problem.solve(pulp.PULP_CBC_CMD(msg=0))

    # ---- Step 9: output ----
    assignment = {}
    for e in E:
        for c in C:
            if pulp.value(x[e][c]) > 0.5:
                assignment[e] = c
                break

    total_cost = sum(pulp.value(M[c]) for c in C)

    return assignment, total_cost






