
import os


def compare_performance(results, metric_name, chart_title, filename):
    """
    Compare algorithms using a performance metric.

    results should be a dictionary:
    {"FCFS": 100, "SSTF": 75, "SCAN": 90}
    """

    if not results:
        print("No results available for comparison.")
        return

    print("\n" + chart_title)
    print("--------------------------------")

    print(f"{'Algorithm':<20}{metric_name:<20}")
    print("--------------------------------")

    for algorithm, value in results.items():
        print(f"{algorithm:<20}{value:<20.2f}")

    # Find the algorithm with the lowest value
    best_algorithm = min(results, key=results.get)

    print("--------------------------------")
    print("Best Performance:", best_algorithm)
    print("Lowest", metric_name + ":", results[best_algorithm])

    # Generate bar chart
    try:
        import matplotlib.pyplot as plt

        os.makedirs("outputs", exist_ok=True)

        algorithms = list(results.keys())
        values = list(results.values())

        plt.figure(figsize=(8, 5))
        plt.bar(algorithms, values)

        plt.title(chart_title)
        plt.xlabel("Algorithms")
        plt.ylabel(metric_name)

        plt.tight_layout()

        chart_path = os.path.join("outputs", filename)
        plt.savefig(chart_path)

        plt.close()

        print("Chart saved at:", chart_path)

    except ImportError:
        print("Matplotlib is not installed.")
        print("Install it using: python -m pip install matplotlib")
