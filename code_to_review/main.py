from fruit_processor import process_fruits, sort_fruits_alphabetically
from fruit_printer import print_fruit_counts, print_most_common_fruit


def main():
    # Sample data - could be replaced with input from file or user
    mixed_fruits = [
        "Apple", "banana", "Orange", "apple", "Banana",
        "kiwi", "ORANGE", "apple", "kiwi", "grape"
    ]

    print("Original fruit list:")
    print(mixed_fruits)

    # Process the fruits
    fruit_counts = process_fruits(mixed_fruits)
    sorted_fruits = sort_fruits_alphabetically(fruit_counts)

    # Display the results
    print_fruit_counts(sorted_fruits)
    print_most_common_fruit(sorted_fruits)


if __name__ == "__main__":
    main()
