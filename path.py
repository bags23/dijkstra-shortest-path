
# ==========================================
# SHORTEST PATH RECONSTRUCTION
# ==========================================

def reconstruct_path(previous, start, destination):
    """Reconstruct the shortest path."""

    path = []
    current = destination

    while current is not None:

        path.append(current)

        if current == start:
            break

        current = previous[current]

    if not path or path[-1] != start:
        return []

    return path[::-1]
