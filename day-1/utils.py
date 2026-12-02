from collections import defaultdict


def get_container_id_counts() -> defaultdict[int, int]:
    """Get the number of times each container ID appears in the puzzle input."""
    id_counts = defaultdict(int)
    with open("./puzzle_input.txt", "r") as f:
        for line in f:
            if line:
                try:
                    container_id = int(line.strip())
                    id_counts[container_id] += 1
                except ValueError:
                    pass
    return id_counts
