from utils import get_container_id_counts


def get_top_three_most_common_ids() -> list[int]:
    """Get the most common ids out of the puzzle input."""
    container_id_counts = get_container_id_counts()
    sorted_ids = sorted(container_id_counts.items(), key=lambda x: x[1], reverse=True)
    return [s[0] for s in sorted_ids[:3]]


if __name__ == "__main__":
    container_ids = get_top_three_most_common_ids()
    result = 1
    for container_id in container_ids:
        result *= container_id
    print(f"The result is: {result}")
