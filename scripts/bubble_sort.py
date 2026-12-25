"""Sort a list with bubble sort."""


def bubble_sort(values):
    """Return a sorted copy of the list values."""
    a = list(values)  # do not change the input
    for i in range(len(a)):
        swapped = False
        # After i passes, the last i entries are in their final position
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        # If nothing was swapped, the list is sorted
        if not swapped:
            break
    return a


if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Original list:", data)
    print("Sorted list:  ", bubble_sort(data))
