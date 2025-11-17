def process_fruits(mixed_fruits):
    """
    Processes a list of mixed fruits into a dictionary with fruit counts.

    Args:
        mixed_fruits (list): List of fruit strings (may contain duplicates)

    Returns:
        dict: Dictionary with fruit names as keys and their counts as values
    """
    fruit_counts = {}

    for fruit in mixed_fruits:
        # Standardize the fruit name by stripping whitespace and making lowercase
        standardized_fruit = fruit.strip().lower()

        if standardized_fruit in fruit_counts:
            fruit_counts[standardized_fruit] += 1
        else:
            fruit_counts[standardized_fruit] = 1

    return fruit_counts


def sort_fruits_alphabetically(fruit_counts):
    """
    Sorts fruit counts alphabetically by fruit name.

    Args:
        fruit_counts (dict): Dictionary of fruit counts

    Returns:
        dict: Sorted dictionary
    """
    return dict(sorted(fruit_counts.items()))
