import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 5, 1, 5], [1, 5, 5, 5]),
        ([], []),
        ([1], [1]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([1, 2, 2, 1], [1, 1, 2, 2]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_modifies_input_in_place():
    numbers = [3, 2, 1]

    result = bubble_sort(numbers)

    assert result is numbers
    assert numbers == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([], 0),
        ([2, -3, 4], 29),
        ((value for value in [1, 2]), 5),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
