"""
Computing Systems - Mission 3, Option 1
Question: Does workload size affect execution time?

Runs two tasks at three input sizes, repeats each run 5 times,
and saves the results to results.csv.

Run locally:  python workload_benchmark.py
"""
import csv
import platform
import random
import statistics
import time

SIZES = [100_000, 1_000_000, 5_000_000]   # small, medium, large
REPEATS = 5


def task_loop_sum(n):
    """Linear task: add up n numbers with a plain Python loop."""
    total = 0
    for i in range(n):
        total += i
    return total


def task_sort(data):
    """Sorting task: sort a copy of the list."""
    return sorted(data)


def time_it(func, *args):
    start = time.perf_counter()
    func(*args)
    return time.perf_counter() - start


def main():
    print("Where this ran: LOCAL (my own device)")
    print("OS:", platform.system(), platform.release())
    print("Python:", platform.python_version())
    print("Processor:", platform.processor())
    print()

    rows = []
    random.seed(42)  # same data every run, for consistency

    for n in SIZES:
        data = [random.random() for _ in range(n)]  # built outside the timer

        loop_times = [time_it(task_loop_sum, n) for _ in range(REPEATS)]
        sort_times = [time_it(task_sort, data) for _ in range(REPEATS)]

        for name, times in (("loop_sum", loop_times), ("sort", sort_times)):
            rows.append({
                "task": name,
                "size": n,
                "runs_s": " ".join(f"{t:.4f}" for t in times),
                "min_s": round(min(times), 4),
                "median_s": round(statistics.median(times), 4),
                "max_s": round(max(times), 4),
            })
            print(f"{name:9} n={n:>9,}  median={statistics.median(times):.4f}s  "
                  f"(min {min(times):.4f}, max {max(times):.4f})")

    with open("results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print("\nSaved results.csv")


if __name__ == "__main__":
    main()
