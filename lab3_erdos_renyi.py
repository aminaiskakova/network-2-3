"""ЛР 3. Сравнение фактической и ожидаемой средней степени графа G(n, p)."""

from math import isclose
from pathlib import Path

import matplotlib
import networkx as nx

matplotlib.use("Agg")
import matplotlib.pyplot as plt


N = 45
P = 0.75
SEED = 42
OUTPUT_DIR = Path(__file__).resolve().parent / "results"


def main():
    graph = nx.gnp_random_graph(N, P, seed=SEED, directed=False)

    # Степень вершины — сколько рёбер к ней подходит.
    degrees = [degree for _, degree in graph.degree()]
    edge_count = graph.number_of_edges()
    total_degree = sum(degrees)
    if len(degrees) != N or nx.number_of_selfloops(graph) != 0:
        raise ValueError("Ожидался граф из 45 вершин без петель.")

    actual_mean = total_degree / len(degrees)
    expected_mean = (N - 1) * P
    absolute_difference = abs(actual_mean - expected_mean)
    relative_difference = 100 * absolute_difference / expected_mean

    # Проверка: каждое ребро прибавляет единицу к степени каждого из двух концов.
    mean_from_edges = 2 * edge_count / N
    if not isclose(actual_mean, mean_from_edges):
        raise ValueError("Средние степени, рассчитанные двумя способами, не совпали.")

    print(f"Параметры: n = {N}, p = {P:.2f}, seed = {SEED}")
    print(f"Число рёбер: {edge_count}")
    print(f"Сумма степеней: {total_degree}")
    print(f"Фактическая средняя степень: {actual_mean:.6f}")
    print(f"Проверка по формуле 2m/n: {mean_from_edges:.6f}")
    print(f"Теоретическая средняя степень (n - 1)p: {expected_mean:.6f}")
    print(f"Абсолютное отклонение: {absolute_difference:.6f}")
    print(f"Относительное отклонение: {relative_difference:.2f}%")

    fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
    # Границы интервалов на полуцелых числах: столбец для каждой целой степени.
    bins = [degree - 0.5 for degree in range(min(degrees), max(degrees) + 2)]
    ax.hist(degrees, bins=bins, color="#4c88b8", edgecolor="white")
    ax.axvline(actual_mean, color="#153c61", label=f"По графу: {actual_mean:.3f}")
    ax.axvline(expected_mean, color="#ad314f", linestyle="--",
               label=f"Ожидание: {expected_mean:.3f}")
    ax.set(title="ЛР 3. Распределение степеней в графе G(45, 0.75)",
           xlabel="Степень вершины", ylabel="Количество вершин")
    ax.set_xticks(range(min(degrees), max(degrees) + 1))
    ax.legend()
    OUTPUT_DIR.mkdir(exist_ok=True)
    fig.savefig(OUTPUT_DIR / "lab3_degrees.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
