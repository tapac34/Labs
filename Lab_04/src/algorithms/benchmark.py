import time
from typing import Callable

from .generators import random_data
from .sorting import bubble_sort, merge_sort


def measure(algorithm: Callable[[list[int]], list[int]], data: list[int], repeats: int) -> float:  # Среднее время работы алгоритма
    total_time = 0

    for i in range(repeats):
        data_copy = list(data)
        start = time.perf_counter()
        algorithm(data_copy)
        end = time.perf_counter()
        total_time += end - start

    return total_time / repeats


def run_benchmark() -> list[dict]:  # Получение результатов benchmark
    sizes = [100, 1000, 10000]
    repeats = 5
    algorithms = [("bubble_sort", bubble_sort, "O(n²)"), ("merge_sort", merge_sort, "O(n log n)")]
    results = []

    for size in sizes:
        data = random_data(size, seed=size)
        for name, algorithm, complexity in algorithms:
            average_time = measure(algorithm, data, repeats)
            results.append({"algorithm": name, "size": size, "repeats": repeats, "time": average_time, "complexity": complexity})

    return results


def save_results(results: list[dict], path: str) -> None:  # Сохранение результатов в Markdown
    with open(path, "w", encoding="utf-8") as file:
        file.write("# Benchmark\n\n")
        file.write("| Алгоритм | Сложность | Размер списка | Повторы | Среднее время, сек. |\n")
        file.write("|---|---|---:|---:|---:|\n")

        for result in results:
            file.write(f"| {result['algorithm']} | {result['complexity']} | {result['size']} | {result['repeats']} | {result['time']:.6f} |\n")


def main() -> None:  # Запуск benchmark
    results = run_benchmark()
    save_results(results, "benchmark.md")

    for result in results:
        print(f"{result['algorithm']} | {result['size']} | {result['time']:.6f} sec.")


if __name__ == "__main__":
    main()
