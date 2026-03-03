#!python


def is_sorted(items):
    """Return True if the given list of items is in non-decreasing order."""
    for index in range(len(items) - 1):
        if items[index] > items[index + 1]:
            return False
    return True


def bubble_sort(items):
    """Sort the given list of items in place using bubble sort."""
    n = len(items)
    # Repeatedly bubble the largest remaining item toward the end
    for i in range(n):
        # After each pass, the last i items are already in place
        swapped = False
        for j in range(0, n - 1 - i):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break


def selection_sort(items):
    """Sort the given list of items in place using selection sort."""
    n = len(items)
    for i in range(n):
        # Find the index of the minimum item in the remaining unsorted portion
        min_index = i
        for j in range(i + 1, n):
            if items[j] < items[min_index]:
                min_index = j
        # Swap the found minimum item into position i
        items[i], items[min_index] = items[min_index], items[i]


def insertion_sort(items):
    """Sort the given list of items in place using insertion sort."""
    for i in range(1, len(items)):
        value = items[i]
        j = i - 1
        # Shift larger items one position to the right
        while j >= 0 and items[j] > value:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = value

