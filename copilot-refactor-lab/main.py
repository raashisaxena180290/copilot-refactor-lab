def bubble_sort(values):
    # This function has been refactored.
    """Sort a mutable sequence in ascending order in place.

    Args:
        values (list): A mutable sequence of comparable items.

    Returns:
        list: The sorted sequence.
    """
    end = len(values)

    while end > 1:
        new_end = 0

        for i in range(end - 1):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                new_end = i + 1

        if new_end == 0:
            break
        end = new_end

    return values


def sum_of_squares(numbers):
    # This function has been simplified.
    """Calculate the sum of the squares of the supplied numbers.

    Args:
        numbers (Iterable[Number]): Numbers to square and sum.

    Returns:
        Number: The sum of all squared numbers.
    """
    return sum(x * x for x in numbers)
