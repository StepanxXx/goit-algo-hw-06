from town_graph import town_graph
from dfs import dfs_iterative
from bfs import bfs_iterative


def main():
    start_node = 'Центр'
    end_node = 'Аеропорт'

    dfs_path = dfs_iterative(town_graph, start_node, end_node)
    dfs_path_all = dfs_iterative(town_graph, start_node)
    bfs_path = bfs_iterative(town_graph, start_node, end_node)
    bfs_path_all = bfs_iterative(town_graph, start_node)

    print(f"Start Node: {start_node}")
    print(f"End Node: {end_node}")
    print(f"DFS Path: {dfs_path}")
    print(f"DFS Path All: {dfs_path_all}")
    print(f"BFS Path: {bfs_path}")
    print(f"BFS Path All: {bfs_path_all}")


if __name__ == "__main__":
    main()
