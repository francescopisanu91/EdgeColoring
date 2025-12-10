import networkx as nx
import max_edge_coloring_solver as mec
import graphical_tool as gt
import numpy as np
import instance_generator as ig
import greedy_algorithm as ga

# MANUAL Graph
# G = nx.Graph()
# G.add_edge(0, 1, weight=4)
# G.add_edge(1, 2, weight=7)
# G.add_edge(2, 3, weight=3)
# G.add_edge(0, 3, weight=5)
# G.add_edge(1, 3, weight=6)

# # Random tree ---not more that (20) ~ 1 min
G = nx.random_labeled_tree(15) 
for edge in nx.edges(G):
    G.add_weighted_edges_from([(edge[0],edge[1],np.random.randint(0,30))])

# Random graph ---not more that (8,15) ~ 1 min
# G = ig.random_graph(8, 12, weighted = True)

print('Initializing IP')
assignment, total_cost = mec.solver(G)

print("Assegnamento archi -> colore:")
edges = list(G.edges())
for e, c in assignment.items():
    u,v = edges[e]
    print(f"  edge {u},{v} -> col {c}")

print(f"\nCosto totale = {total_cost}")


greedy_assignment, greedy_total_cost, greedy_color = ga.greedy_mec(G)
print('Greedy Assignment:', greedy_assignment)
print('Greedy Cost:', greedy_total_cost)
print('Greedy Assignment:', greedy_color)

gt.draw_weighted_graph(G)
