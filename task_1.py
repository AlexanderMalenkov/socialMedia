import math

def dijkstra(graph, start):
    n = len(graph)

    # расстояния до вершин
    distances = [math.inf] * n
    distances[start] = 0

    # посещённые вершины
    visited = [False] * n

    for _ in range(n):
        # поиск вершины с минимальным расстоянием
        min_distance = math.inf
        min_vertex = -1

        for v in range(n):
            if not visited[v] and distances[v] < min_distance:
                min_distance = distances[v]
                min_vertex = v

        # если вершина не найдена — выход
        if min_vertex == -1:
            break

        visited[min_vertex] = True

        # обновление расстояний до соседей
        for neighbor in range(n):
            weight = graph[min_vertex][neighbor]

            # 0 означает отсутствие ребра
            if weight > 0 and not visited[neighbor]:
                new_distance = distances[min_vertex] + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance

    return distances


# Матрица смежности графа
graph = [
    [0, 7, 9, 0, 0, 14],
    [7, 0, 10, 15, 0, 0],
    [9, 10, 0, 11, 0, 2],
    [0, 15, 11, 0, 6, 0],
    [0, 0, 0, 6, 0, 9],
    [14, 0, 2, 0, 9, 0]
]

start_vertex = 0

distances = dijkstra(graph, start_vertex)

print(f"Кратчайшие пути от вершины {start_vertex}:")

for vertex, distance in enumerate(distances):
    print(f"До вершины {vertex}: {distance}")