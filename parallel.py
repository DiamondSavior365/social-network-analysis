
from mpi4py import MPI
import argparse

from graph import load_graph
from bfs import closeness_centrality


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "dataset", choices=["facebook", "twitter"]
    )
    args = parser.parse_args()

    # Rank 0 loads the graph
    if rank == 0:
        file_path = f"datasets/{args.dataset}_combined.txt.gz"
        directed = args.dataset == "twitter"

        print("Loading graph...")
        graph = load_graph(file_path, directed)

        print("Dataset:", args.dataset)
        print("Nodes:", len(graph))
        print("MPI Processes:", size)
        print("Starting parallel computation...", flush=True)
    else:
        graph = None

    # Synchronize before starting the timer
    comm.Barrier()
    start_time = MPI.Wtime()

    # Broadcast graph to all processes
    graph = comm.bcast(graph, root=0)

    nodes = sorted(graph.keys())

    # Distribute starting nodes using round-robin
    local_nodes = nodes[rank::size]

    local_results = {}

    # Each process independently calculates centrality
    for node in local_nodes:
        local_results[node] = closeness_centrality(
            graph, node
        )

    # Gather results from all processes
    gathered_results = comm.gather(
        local_results, root=0
    )

    if rank == 0:
        results = {}

        for process_results in gathered_results:
            results.update(process_results)

    # Synchronize before stopping the timer
    comm.Barrier()
    end_time = MPI.Wtime()

    if rank == 0:
        runtime = end_time - start_time

        top_five = sorted(
            results.items(),
            key=lambda item: item[1],
            reverse=True
        )[:5]

        average = sum(results.values()) / len(results)

        with open("output.txt", "w") as file:
            for node, centrality in sorted(results.items()):
                file.write(f"{node} {centrality:.10f}\n")

        print("\nTop 5 Nodes:")

        for node, centrality in top_five:
            print(f"Node {node}: {centrality:.10f}")

        print(f"\nAverage Centrality: {average:.10f}")
        print(f"Parallel Runtime: {runtime:.4f} seconds")


if __name__ == "__main__":
    main()
