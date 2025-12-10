import networkx as nx
import matplotlib.pyplot as plt

def draw_weighted_graph(G, layout="spring", node_size=600, font_size=12):
    """
    Disegna un grafo NetworkX con etichette di peso sugli archi.

    Parametri:
        G : grafo NetworkX con attributo 'weight' sugli archi
        layout : "spring", "circular", "kamada" oppure "random"
        node_size : dimensione nodi
        font_size : font delle etichette
    """

    # Scegli il layout
    if layout == "spring":
        pos = nx.spring_layout(G, seed=1)
    elif layout == "circular":
        pos = nx.circular_layout(G)
    elif layout == "kamada":
        pos = nx.kamada_kawai_layout(G)
    elif layout == "random":
        pos = nx.random_layout(G)
    else:
        pos = nx.spring_layout(G, seed=1)

    # Disegna nodi e archi
    plt.figure(figsize=(7,7))
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=node_size,
        font_size=font_size,
        edge_color="black"
    )

    # Etichette dei pesi
    edge_labels = {(u, v): G[u][v].get("weight", "") for u, v in G.edges()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=font_size)

    plt.title("Weighted Graph")
    plt.axis("off")
    plt.show()