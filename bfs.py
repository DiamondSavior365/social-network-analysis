
from collections import deque


def bfs(graph, source):
    distances = {source: 0}
    queue = deque([source])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def closeness_centrality(graph, source):
    distances = bfs(graph, source)

    n = len(graph)
    total_distance = sum(distances.values())

    if total_distance == 0:
        return 0.0

    # Handle unreachable nodes
    if len(distances) != n:
        return 0.0

    return (n - 1) / total_distance



if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B"],
        "F": ["C"]
    }

    print(bfs(graph, "A"))
    print("Closeness Centrality:", closeness_centrality(graph, "A"))
