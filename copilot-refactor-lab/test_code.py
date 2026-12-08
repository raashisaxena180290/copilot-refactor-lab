from main import bubble_sort, sum_of_squares


def test_bubble_sort_empty_list():
    assert bubble_sort([]) == []


def test_bubble_sort_single_element():
    assert bubble_sort([5]) == [5]


def test_bubble_sort_sorted_list():
    assert bubble_sort([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_bubble_sort_unsorted_list():
    assert bubble_sort([4, 2, 1, 3]) == [1, 2, 3, 4]


def test_sum_of_squares_empty_list():
    assert sum_of_squares([]) == 0


def test_sum_of_squares_single_number():
    assert sum_of_squares([5]) == 25


def test_sum_of_squares_multiple_numbers():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_negative_numbers():
    assert sum_of_squares([-1, -2, -3]) == 14