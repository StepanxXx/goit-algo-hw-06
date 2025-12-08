import networkx as nx

def dfs_iterative(graph: nx.Graph, start: str, end: str = None) -> list[str]:
    visited = set()
    stack = [start]
    result = []
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            result.append(vertex)
            visited.add(vertex)
            stack.extend(reversed(list(graph[vertex])))
            if vertex == end:
                break
    return result

if __name__ == '__main__':
    # Тестування алгоритму
    graph = nx.Graph({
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
    })
    print(dfs_iterative(graph, 'A'))
    print(dfs_iterative(graph, 'A', 'F'))
