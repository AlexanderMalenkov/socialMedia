import networkx as nx

# Параметры графа
n = 15
p = 0.85

# Генерация графа Эрдёша-Реньи
G = nx.erdos_renyi_graph(n, p)

# Степени всех вершин
degrees = [degree for node, degree in G.degree()]

# Средняя степень вершины (экспериментальная)
average_degree_exp = sum(degrees) / n

# Средняя степень по формуле
average_degree_theory = p * (n - 1)

print("Модель Эрдёша-Реньи")
print(f"Количество вершин: {n}")
print(f"Вероятность появления ребра: {p}")

print("\nСтепени вершин:")
print(degrees)

print(f"\nСредняя степень (эксперимент): {average_degree_exp:.2f}")
print(f"Средняя степень (по формуле): {average_degree_theory:.2f}")