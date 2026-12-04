def bubble_sort(items):
    """Return a sorted copy of an iterable using an optimized bubble sort.

    Args:
        items: An iterable containing comparable values.

    Returns:
        A new list containing the values in ascending order.

    Example:
        >>> bubble_sort([3, 1, 2])
        [1, 2, 3]
    """
    # This bubble_sort function has been refactored for efficiency.
    items = list(items)

    for end in range(len(items) - 1, 0, -1):
        swapped = False

        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True

        if not swapped:
            break

    return items


def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each value multiplied by itself. This is ``0`` for an
        empty iterable.

    Example:
        >>> sum_of_squares([1, 2, 3])
        14
    """
    # This sum_of_squares function has been simplified.
    return sum(number * number for number in numbers)
