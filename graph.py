import gzip


def load_graph(file_path, directed=False):
    graph = {}

    with gzip.open(file_path, "rt") as file:
        for line in file:
            if not line.strip() or line.startswith("#"):
                continue

            u, v = map(int, line.split())

            if u not in graph:
                graph[u] = set()

            if v not in graph:
                graph[v] = set()

            graph[u].add(v)

            if not directed:
                graph[v].add(u)

    # Convert sets to lists for efficient BFS traversal
    return {node: list(neighbors)
            for node, neighbors in graph.items()}


if __name__ == "__main__":
    facebook = load_graph(
        "datasets/facebook_combined.txt.gz",
        directed=False
    )

    twitter = load_graph(
        "datasets/twitter_combined.txt.gz",
        directed=True
    )

    print("Facebook Graph")
    print("Nodes:", len(facebook))
    print("Edges:", sum(map(len, facebook.values())) // 2)

    print("\nTwitter Graph")
    print("Nodes:", len(twitter))
    print("Edges:", sum(map(len, twitter.values())))
