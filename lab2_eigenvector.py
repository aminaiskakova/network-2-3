"""ЛР 2. Центральность в собственных векторах для графа из 26 вершин."""

from pathlib import Path

import matplotlib
import networkx as nx

matplotlib.use("Agg")  # Сохраняем рисунок в PNG, не открывая окно.
import matplotlib.pyplot as plt


OUTPUT_DIR = Path(__file__).resolve().parent / "results"


def build_graph():
    """Создаёт вручную заданный цикл с пятью дополнительными рёбрами."""
    # Это порядок обхода рёбер по кольцу, а не порядок точек на графике.
    cycle = [
        2, 1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 11, 13,
        15, 14, 16, 17, 18, 19, 20, 21, 22, 23, 25, 24, 26,
    ]
    graph = nx.cycle_graph(cycle)
    graph.add_edges_from([
        (12, 13), (13, 14),  # Два треугольника у центральной вершины.
        (25, 26), (26, 1),   # Два треугольника у замыкания кольца.
        (7, 19),            # Связь между двумя ветвями, ближе к центру.
    ])
    return graph


def main():
    graph = build_graph()
    nodes = list(range(1, 27))
    if set(graph) != set(nodes) or not nx.is_connected(graph):
        raise ValueError("Граф должен быть связным и содержать вершины от 1 до 26.")

    # Две похожие области графа замедляют сходимость степенного метода.
    centrality = nx.eigenvector_centrality(graph, max_iter=50_000, tol=1e-12)

    # Никакой сортировки по центральности: ось X задана номерами вершин.
    values = [centrality[node] for node in nodes]
    segments = ((1, 6, -1), (6, 13, 1), (13, 20, -1), (20, 26, 1))
    for start, end, direction in segments:
        if not all(
            direction * (centrality[node + 1] - centrality[node]) > 0
            for node in range(start, end)
        ):
            raise ValueError(f"На участке {start}–{end} нарушен требуемый профиль.")
    if max(centrality, key=centrality.get) != 13:
        raise ValueError("Глобальный максимум должен быть в вершине 13.")

    print(f"Вершин: {graph.number_of_nodes()}, рёбер: {graph.number_of_edges()}")
    print("Вершина  Степень  Центральность")
    for node in nodes:
        print(f"{node:7d}  {graph.degree[node]:7d}  {centrality[node]:.8f}")
    print("Пик: вершина 13. Боковые минимумы: вершины 6 и 20.")

    fig, ax = plt.subplots(figsize=(10, 4.5), layout="constrained")
    ax.plot(nodes, values, color="#2563a0", marker="o", markersize=4)
    ax.scatter([6, 20], [centrality[6], centrality[20]], color="#be7021",
               zorder=3, label="Боковые минимумы")
    ax.scatter(13, centrality[13], color="#ad314f", zorder=3, label="Максимум")
    ax.set(title="ЛР 2. Центральность в собственных векторах",
           xlabel="Номер вершины", ylabel="Центральность")
    ax.set_ylim(bottom=0)
    ax.set_xticks(nodes)
    ax.grid(alpha=0.25)
    ax.legend()
    OUTPUT_DIR.mkdir(exist_ok=True)
    fig.savefig(OUTPUT_DIR / "lab2_centrality.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
