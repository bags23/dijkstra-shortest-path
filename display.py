
# ==========================================
# DISPLAY SHORTEST PATH RESULTS
# ==========================================

def display_results(start, destination, distances, path):
    """Display the shortest path and total distance."""

    print("\n================================")
    print("       SHORTEST PATH RESULT")
    print("================================")

    if not path:
        print(f"No path exists from {start} to {destination}.")
        return

    print(f"Starting node : {start}")
    print(f"Destination   : {destination}")
    print(f"Shortest path : {' -> '.join(path)}")
    print(f"Total distance: {distances[destination]}")

    print("================================")
