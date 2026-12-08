def bubble_sort(values):
    """
    Sort a list of numbers in ascending order using the Bubble Sort algorithm.

    This version includes an optimization that stops the algorithm early
    if no swaps occur during a pass, indicating that the list is already sorted.

    Args:
        values (list): A list of numbers to sort.

    Returns:
        list: The sorted list in ascending order.
    """

    # Refactored: Added an early-exit optimization to improve efficiency.
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """
    Calculate the sum of the squares of all numbers in a list.

    This implementation uses a generator expression with the built-in
    sum() function to keep the code concise and efficient.

    Args:
        numbers (list): A list of numeric values.

    Returns:
        int | float: The sum of the squared values.
    """

    # Simplified: Uses a generator expression with sum().
    return sum(number * number for number in numbers)