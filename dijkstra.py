import networkx as nx
from collections import namedtuple
DijkstraRow = namedtuple('DijkstraRow', ['vertex', 'known', 'cost', 'weight', 'path', "full_path"] )

def dijkstra(graph: nx.Graph, start: str) -> dict[str, DijkstraRow]:
    # Ініціалізація відстаней та множини невідвіданих вершин
    distances = {vertex: DijkstraRow(
            vertex=vertex, known=False, cost=float('infinity'),
            weight=float('infinity'), path="", full_path=[]
        ) for vertex in graph}
    distances[start] = DijkstraRow(start, True, 0, 0, start, [])
    unvisited = list(graph.nodes())

    while unvisited:
        # Знаходження вершини з найменшою відстанню серед невідвіданих
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex].cost)

        # Якщо поточна відстань є нескінченністю, то ми завершили роботу
        if distances[current_vertex].cost == float('infinity'):
            break

        for neighbor in graph[current_vertex].keys():
            weight = graph[current_vertex][neighbor]["weight"]
            distance = distances[current_vertex].cost + weight

            # Якщо нова відстань коротша, то оновлюємо найкоротший шлях
            if distance < distances[neighbor].cost:
                distances[neighbor] = DijkstraRow(neighbor, True, distance, weight, current_vertex, 
                                        distances[current_vertex].full_path + [current_vertex] )

        # Видаляємо поточну вершину з множини невідвіданих
        unvisited.remove(current_vertex)

    return distances


if __name__ == '__main__':
    # Тестування алгоритму
    graph = nx.Graph()
    graph_dict = {
        'A': {'B': 1, 'C': 2},
        'B': {'D': 3, 'E': 4},
        'C': {'F': 5},
        'D': {'G': 6},
        'E': {'H': 7},
        'F': {'I': 8},
        'G': {'J': 9},
        'H': {'K': 10},
        'I': {'L': 11},
        'J': {'M': 12},
        'K': {'N': 13},
        'L': {'O': 14},
        'M': {'P': 15},
        'N': {'Q': 16},
        'O': {'R': 17},
        'P': {'S': 18},
        'Q': {'T': 19},
        'R': {'U': 20},
        'S': {'V': 21},
        'T': {'W': 22},
        'U': {'X': 23},
        'V': {'Y': 24},
        'W': {'Z': 25},
    }
    for node, neighbors in graph_dict.items():
        for neighbor_, weight_ in neighbors.items():
            graph.add_edge(node, neighbor_, weight=weight_)
    distances_dijkstra = dijkstra(graph, 'A')
    print(f"{'vertex':<7} {'known':<7} {'cost':<7} {'weight':<7} {'path':<7} {'full_path':<20}")
    for _, record in distances_dijkstra.items():
        print(f"{record.vertex:<7} {str(record.known):<7} {record.cost:<7} {record.weight:<7} "
            f"{record.path:<7} {str(record.full_path):<20}")
