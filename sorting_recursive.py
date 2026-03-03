#!python


def merge(items1, items2):
    """Merge given lists of items, each assumed to already be in sorted order,
    and return a new list containing all items in sorted order.
    
    Running time: O(n + m) — linear in the total number of elements
                   (n = len(items1), m = len(items2))
    Memory usage: O(n + m) — we create a brand new list to hold the merged results
    """
    result = []
    i = 0  # pointer for items1
    j = 0  # pointer for items2
    
    # Repeat until one list is empty
    while i < len(items1) and j < len(items2):
        # Find minimum item in both lists and append it
        if items1[i] <= items2[j]:
            result.append(items1[i])
            i += 1
        else:
            result.append(items2[j])
            j += 1
    
    # Append remaining items in non-empty list
    result.extend(items1[i:])   # if items1 still has elements
    result.extend(items2[j:])   # if items2 still has elements
    
    return result

    
def split_sort_merge(items):
    """Sort given items by splitting list into two approximately equal halves,
    sorting each with an iterative sorting algorithm, and merging results into
    a list in sorted order.
    
    Running time: O(n^2) — each half is sorted with an O(k^2) algorithm
                   (insertion sort) and k is about n/2, so the dominant
                   cost is quadratic; splitting and merging are linear.
    Memory usage: O(n) — we allocate copies of the halves and the merged
                   output, all proportional to the input size.
    """
    n = len(items)
    if n <= 1:
        # Already sorted; return a shallow copy to avoid mutating caller's list
        return list(items)

    mid = n // 2
    left = items[:mid]
    right = items[mid:]

    def _insertion_sort(values):
        """Simple iterative insertion sort used for this helper."""
        result = list(values)
        for i in range(1, len(result)):
            j = i
            while j > 0 and result[j - 1] > result[j]:
                result[j - 1], result[j] = result[j], result[j - 1]
                j -= 1
        return result

    left_sorted = _insertion_sort(left)
    right_sorted = _insertion_sort(right)
    return merge(left_sorted, right_sorted)

    
def merge_sort(items):
    """Sort given items by splitting list into two approximately equal halves,
    sorting each recursively, and merging results into a list in sorted order.
    
    Running time: O(n log n) — in the best, average, and worst cases we
                   have log n levels of recursion and do O(n) work to
                   merge at each level.
    Memory usage: O(n) — we create new lists for each merge; the total
                   additional space used at any time is proportional to n.
    """
    # Base case: a list of length 0 or 1 is already sorted
    if len(items) <= 1:
        return list(items)

    # Split items list into approximately equal halves
    mid = len(items) // 2
    left = items[:mid]
    right = items[mid:]

    # Recursively sort each half
    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)

    # Merge sorted halves into one list in sorted order
    return merge(left_sorted, right_sorted)


def partition(items, low, high):
    """Return index `p` after in-place partitioning given items in range
    `[low...high]` by choosing a pivot (last item in the range) from
    that range, moving pivot into index `p`, items less than pivot into range
    `[low...p-1]`, and items greater than pivot into range `[p+1...high]`.
    
    Running time: O(n) — for a sublist of length n we scan the range
                   `[low...high]` once, doing constant work per element.
    Memory usage: O(1) — all swaps are done in place with a constant
                   amount of extra storage.
    """
    # Choose the last element in the range as the pivot (Lomuto partition scheme)
    pivot = items[high]
    i = low

    # Loop through all items in range [low...high-1]
    for j in range(low, high):
        if items[j] < pivot:
            items[i], items[j] = items[j], items[i]
            i += 1

    # Move pivot item into its final position at index i
    items[i], items[high] = items[high], items[i]
    return i


def quick_sort(items, low=None, high=None):
    """Sort given items in place by partitioning items in range `[low...high]`
    around a pivot item and recursively sorting each remaining sublist range.
    
    Best case running time: O(n log n) — when the pivot splits the list
                             into two roughly equal halves at each step,
                             giving log n levels of recursion with O(n)
                             work per level.
    Worst case running time: O(n^2) — when the pivot always ends up at
                              one extreme (for example, already sorted
                              input with last-element pivot), giving n
                              levels of recursion with O(n) work each.
    Memory usage: O(log n) in the best and average cases and O(n) in
                   the worst case — due to the recursion stack depth.
    """
    # Initialize default bounds on the first call
    if low is None or high is None:
        if not items:
            return
        low = 0
        high = len(items) - 1

    # Base case: range is empty or has one element (already sorted)
    if low >= high:
        return

    # Partition items in place around a pivot and get index of pivot
    pivot_index = partition(items, low, high)

    # Recursively sort each sublist range
    quick_sort(items, low, pivot_index - 1)
    quick_sort(items, pivot_index + 1, high)