"""
Завдання 3

Реалізуйте алгоритм Дейкстри для знаходження найкоротшого шляху в розробленому графі: додайте у граф ваги до ребер та знайдіть найкоротший шлях між всіма вершинами графа.

Критерії прийняття:

У граф додано ваги ребер, програмно реалізовано алгоритм Дейкстри для знаходження найкоротшого шляху в розробленому графі.
"""

from dijkstra import dijkstra
from town_graph import town_graph

if __name__ == '__main__':
    distances_dijkstra = dijkstra(town_graph, 'Центр')
    print(f"{'vertex':<15} {'known':<7} {'cost':<7} {'weight':<7} {'path':<15} {'full_path':<20}")
    for _, record in distances_dijkstra.items():
        print(f"{record.vertex:<15} {str(record.known):<7} {record.cost:<7.1f} "
            f"{record.weight:<7.1f} {record.path:<15} {str(record.full_path):<20}")
