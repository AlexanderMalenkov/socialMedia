import networkx as nx

# Создаём граф
G = nx.Graph()

# Добавляем рёбра
G.add_edges_from([
    ('A', 'B'),
    ('A', 'C'),
    ('A', 'D')
])

# Вычисляем eigenvector centrality
centrality = nx.eigenvector_centrality(G)

# Вывод результатов
print("Центральность вершин:\n")

for node, value in centrality.items():
    print(f"{node}: {value:.4f}")