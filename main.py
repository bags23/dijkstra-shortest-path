
from graph import create_graph
from dijkstra import dijkstra
from path import reconstruct_path
from display import display_results


def main():
    """Run the shortest path application."""

    print("\n================================")
    print("   DIJKSTRA SHORTEST PATH FINDER")
    print("================================")

    graph = create_graph()

    print("\nAvailable nodes:")
    print(", ".join(graph.keys()))

    start = input("\nEnter starting node: ").strip().upper()
    destination = input("Enter destination node: ").strip().upper()

    if start not in graph or destination not in graph:
        print("Error: Invalid node selection.")
        return

    distances, previous = dijkstra(graph, start)

    shortest_path = reconstruct_path(
        previous, start, destination
    )

    display_results(
        start, destination, distances, shortest_path
    )


if __name__ == "__main__":
    main()
