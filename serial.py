
import time
import argparse

from graph import load_graph
from bfs import closeness_centrality


def serial_closeness(graph):
    results = {}

    for node in graph:
        results[node] = closeness_centrality(graph, node)

    return results


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("dataset", choices=["facebook", "twitter"])

    args = parser.parse_args()

    file_path = f"datasets/{args.dataset}_combined.txt.gz"
    directed = args.dataset == "twitter"

    print("Loading graph...")
    graph = load_graph(file_path, directed)

    print("Dataset:", args.dataset)
    print("Nodes:", len(graph))
    print("Starting serial computation...", flush=True)

    start_time = time.perf_counter()

    results = serial_closeness(graph)

    end_time = time.perf_counter()

    runtime = end_time - start_time

    # Find the top five nodes
    top_five = sorted(
        results.items(),
        key=lambda item: item[1],
        reverse=True
    )[:5]

    average = sum(results.values()) / len(results)

    # Save all centrality values
    with open("output.txt", "w") as file:
        for node, centrality in sorted(results.items()):
            file.write(f"{node} {centrality:.10f}\n")

    print("\nTop 5 Nodes:")

    for node, centrality in top_five:
        print(f"Node {node}: {centrality:.10f}")

    print(f"\nAverage Centrality: {average:.10f}")
    print(f"Serial Runtime: {runtime:.4f} seconds")


if __name__ == "__main__":
    main()
