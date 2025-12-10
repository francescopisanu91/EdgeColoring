import networkx as nx
import random

def random_graph(n, m, weighted=False, wmin=1, wmax=10, seed=None):
    """
    Genera un grafo semplice casuale con:
        n = numero nodi
        m = numero archi (senza ripetizioni, no self-loops)
        weighted = True → aggiunge pesi agli archi
    """

    if seed is not None:
        random.seed(seed)

    # Limite massimo archi possibili in un semplice grafo non orientato
    max_edges = n * (n - 1) // 2
    if m > max_edges:
        raise ValueError(f"m troppo grande: max per n={n} è {max_edges}")

    # Prendi tutte le possibili coppie (u,v) con u < v
    all_edges = [(u, v) for u in range(n) for v in range(u+1, n)]

    # Estrai m archi casuali
    chosen = random.sample(all_edges, m)

    # Costruisci il grafo
    G = nx.Graph()
    G.add_nodes_from(range(n))

    if weighted:
        for u, v in chosen:
            w = random.randint(wmin, wmax)
            G.add_edge(u, v, weight=w)
    else:
        G.add_edges_from(chosen)

    return G
