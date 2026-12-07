import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([5, 2, 9, 1, 5], [1, 2, 5, 5, 9]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([], []),
        ([4, -2, 0, -7], [-7, -2, 0, 4]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_does_not_modify_input():
    numbers = [3, 1, 2]

    bubble_sort(numbers)

    assert numbers == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([0, 0, 0], 0),
        ([-1, -2, 3], 14),
        ([2.5, 1.5], 8.5),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == pytest.approx(expected)


def test_sum_of_squares_accepts_iterable():
    assert sum_of_squares(number for number in range(4)) == 14
