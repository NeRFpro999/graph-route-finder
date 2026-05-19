# Graph Route Finder
from collections import deque


def display_graph(graph):
    print("Map:")
    for location, neighbours in graph.items():
        print(f"{location} -> {', '.join(neighbours)}")


def bfs_shortest_path(graph, start, goal):
    """
    Uses Breadth-First Search to find the shortest path
    between two locations in an unweighted graph.
    """

    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        current_location = path[-1]

        if current_location == goal:
            return path

        if current_location not in visited:
            visited.add(current_location)

            for neighbour in graph[current_location]:
                new_path = path + [neighbour]
                queue.append(new_path)

    return None


def dfs_find_path(graph, start, goal):
    """
    Uses Depth-First Search to find a path between two locations.
    DFS explores deeply first, so the path it finds is not always the shortest.
    """

    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        current_location = path[-1]

        if current_location == goal:
            return path

        if current_location not in visited:
            visited.add(current_location)

            for neighbour in reversed(graph[current_location]):
                new_path = path + [neighbour]
                stack.append(new_path)

    return None


def print_path(algorithm_name, path, start, goal):
    if path:
        print(f"{algorithm_name} path from {start} to {goal}:")
        print(" -> ".join(path))
        print(f"Number of stops: {len(path) - 1}")
    else:
        print(f"No path found from {start} to {goal}.")


def main():
    graph = {
        "School": ["Library", "Station"],
        "Library": ["School", "Park"],
        "Station": ["School", "Mall"],
        "Park": ["Library", "Mall"],
        "Mall": ["Station", "Park"]
    }

    display_graph(graph)

    print()
    start = "School"
    goal = "Mall"

    bfs_path = bfs_shortest_path(graph, start, goal)
    dfs_path = dfs_find_path(graph, start, goal)

    print_path("BFS shortest", bfs_path, start, goal)
    print()
    print_path("DFS first found", dfs_path, start, goal)

    print()
    print("Comparison:")
    print("BFS is better here if we want the shortest route by number of stops.")
    print("DFS is useful for exploring paths, but it may not find the shortest one first.")


if __name__ == "__main__":
    main()
    