from src import Graph

# Undirected graph
g = Graph()
g.add_node("A")
g.add_node("B")
g.add_edge("A", "B")

print(g.nodes())   # {'A', 'B'}
print(g.neighbors("A"))  # {'B'}
print(g.edges())   # {('A', 'B')}

# Directed graph
dg = Graph(directed=True)
dg.add_edge("X", "Y")
print(dg.neighbors("X"))  # {'Y'}
print(dg.neighbors("Y"))  # set()
print(dg.edges())         # {('X', 'Y')}
