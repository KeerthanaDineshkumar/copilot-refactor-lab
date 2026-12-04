import pytest

from main import bubble_sort, sum_of_squares


def test_bubble_sort_orders_values():
    """Bubble sort should return values in ascending order."""
    assert bubble_sort([3, 1, 4, 2]) == [1, 2, 3, 4]


def test_bubble_sort_does_not_modify_input():
    """Bubble sort should leave the original list unchanged."""
    values = [2, 1]

    assert bubble_sort(values) == [1, 2]
    assert values == [2, 1]


def test_bubble_sort_handles_empty_and_sorted_iterables():
    """Bubble sort should handle empty and already sorted iterables."""
    assert bubble_sort([]) == []
    assert bubble_sort((1, 2, 3)) == [1, 2, 3]


def test_bubble_sort_accepts_a_generator():
    """Bubble sort should accept any iterable, including a generator."""
    values = (value for value in [3, 2, 1])

    assert bubble_sort(values) == [1, 2, 3]


def test_sum_of_squares_calculates_total():
    """Sum of squares should add the square of every number."""
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_handles_empty_iterable():
    """Sum of squares should return zero for no numbers."""
    assert sum_of_squares([]) == 0


def test_sum_of_squares_accepts_a_generator():
    """Sum of squares should accept a generator iterable."""
    values = (value for value in [-2, 0, 2])

    assert sum_of_squares(values) == 8
    
