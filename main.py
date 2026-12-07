def bubble_sort(numbers):
    """Sort a list of numbers in ascending order using bubble sort.

    Args:
        numbers: An iterable of sortable numbers.

    Returns:
        A new list containing the numbers in ascending order.
    """
    # This function has been refactored.
    numbers = numbers.copy()
    end = len(numbers)

    while end > 1:
        swapped = False
        for i in range(end - 1):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                swapped = True

        if not swapped:
            break
        end -= 1

    return numbers


def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """
    # This function has been simplified.
    return sum(n * n for n in numbers)

