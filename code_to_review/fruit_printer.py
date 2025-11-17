def print_fruit_counts(fruit_counts):
    """
    Prints fruit counts in a readable format.

    Args:
        fruit_counts (dict): Dictionary of fruit counts
    """
    print("\nFruit Counts:")
    print("-" * 30)
    for fruit, count in fruit_counts.items():
        print(f"{fruit.title():<15}: {count}")
    print("-" * 30)


def print_most_common_fruit(fruit_counts):
    """
    Prints the most common fruit and its count.

    Args:
        fruit_counts (dict): Dictionary of fruit counts
    """
    if not fruit_counts:
        print("No fruits to analyze.")
        return

    most_common = max(fruit_counts.items(), key=lambda item: item[1])
    print(f"\nMost Common Fruit: {most_common[0].title()} ({most_common[1]})")
