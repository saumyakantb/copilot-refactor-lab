"""Utility functions for sorting and aggregating numeric values."""


def bubble_sort(numbers):
    """Sort a list of numbers in place in ascending order.

    Args:
        numbers (list): Numeric values to sort.

    Returns:
        list: The sorted list object.

    Note:
        This function modifies ``numbers`` in place.
    """
    for i in range(len(numbers)):
        swapped = False

        for j in range(len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers


def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers (Iterable[Number]): Values to square and sum.

    Returns:
        Number: The sum of each value multiplied by itself.
    """
    return sum(n * n for n in numbers)