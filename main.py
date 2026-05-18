# Graph Route Finder
def display_graph(graph):
    print("Map:")
    for location, neighbours in graph.items():
        print(f"{location} -> {', '.join(neighbours)}")


def main():
    graph = {
        "School": ["Library", "Station"],
        "Library": ["School", "Park"],
        "Station": ["School", "Mall"],
        "Park": ["Library", "Mall"],
        "Mall": ["Station", "Park"]
    }

    display_graph(graph)


if __name__ == "__main__":
    main()
