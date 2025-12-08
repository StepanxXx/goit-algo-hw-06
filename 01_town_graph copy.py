import networkx as nx
import matplotlib.pyplot as plt
from town_graph import town_graph


def main():
    # Візуалізація графа
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(town_graph, k=2, iterations=50)

    # Малюємо вершини та ребра
    nx.draw_networkx_nodes(town_graph, pos, node_color='lightblue',
                        node_size=2000, alpha=0.9)
    nx.draw_networkx_labels(town_graph, pos, font_size=10, font_weight='bold')
    nx.draw_networkx_edges(town_graph, pos, width=2, alpha=0.6)

    # Додаємо ваги на ребра
    edge_labels = nx.get_edge_attributes(town_graph, 'weight')
    nx.draw_networkx_edge_labels(town_graph, pos, edge_labels=edge_labels, font_size=8)

    plt.title('Транспортна мережа міста (відстані в км)', fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('town_graph.png')

    # Аналіз основних характеристик графа
    print("=== Аналіз транспортної мережі міста ===\n")

    print()
    is_connected = nx.is_connected(town_graph)  # True
    print(f"Кількість вершин (локацій): {town_graph.number_of_nodes()}")
    print(f"Кількість ребер (доріг): {town_graph.number_of_edges()}")
    print(f"Мережа зв'язана: {is_connected}")

    print()
    print("Ступінь центральності:")
    degree_centrality = nx.degree_centrality(town_graph)
    for place, centrality in degree_centrality.items():
        print(f"  {place}: {centrality}")

    print()
    print("Близькість:")
    closeness_centrality = nx.closeness_centrality(town_graph)
    for place, closeness in closeness_centrality.items():
        print(f"  {place}: {closeness}")

    print()
    print("Посередництво:")
    betweenness_centrality = nx.betweenness_centrality(town_graph)
    for place, betweenness in betweenness_centrality.items():
        print(f"  {place}: {betweenness}")

    print()
    print("Найкоротший шлях між двома вузлами:")
    nodes_path = []
    town_nodes = list(town_graph.nodes())
    count_nodes = town_graph.number_of_nodes()
    for i in range(count_nodes):
        for j in range(i + 1, count_nodes):
            nodes_path.append((town_nodes[i], town_nodes[j]))
    for source, target in nodes_path:
        print(f"  {source} -> {target} {nx.shortest_path_length(town_graph, source=source, target=target)}: {
            nx.shortest_path(town_graph, source=source, target=target)}")


    print()
    print(f"Середній шлях: {nx.average_shortest_path_length(town_graph)}")


    print()
    print("Ступінь вершин (кількість з'єднань):")
    degree = town_graph.degree()
    for place, degree in degree:
        print(f"  {place}: {degree}")

    # Додаткова інформація
    print(f"\nСередній ступінь вершин: {
        sum(dict(town_graph.degree()).values()) / town_graph.number_of_nodes():.2f}")
    print(f"Загальна довжина всіх доріг: {sum(edge_labels.values()):.1f} км")



if __name__ == '__main__':
    main()
