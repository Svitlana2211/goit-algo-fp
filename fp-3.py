import heapq

def dijkstra(graph, start):
    # Ініціалізація відстаней: безмежність (∞), окрім стартової вершини
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0

    # Бінарна купа: (відстань, вершина)
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # Якщо знайдено кращий шлях раніше — пропустити
        if current_distance > distances[current_vertex]:
            continue

        # Оновлення відстаней до сусідів
        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

# Створення зваженого графа (список суміжності)
graph = {
    'A': [('B', 5), ('C', 1)],
    'B': [('A', 5), ('C', 2), ('D', 1)],
    'C': [('A', 1), ('B', 2), ('D', 4), ('E', 8)],
    'D': [('B', 1), ('C', 4), ('E', 3)],
    'E': [('C', 8), ('D', 3)]
}

# Запуск алгоритму Дейкстри від вершини 'A'
shortest_paths = dijkstra(graph, 'A')

# Виведення результатів
for vertex in shortest_paths:
    print(f"Найкоротша відстань від A до {vertex}: {shortest_paths[vertex]}")
