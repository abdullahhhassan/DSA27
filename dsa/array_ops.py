
from __future__ import annotations

from dsa.array import Array


def find(arr, target, size=None):
    if size is None:
        size = len(arr)

    for i in range(size):
        if arr[i] == target:
            return i

    return -1


def is_sorted(arr, size=None):
    if size is None:
        size = len(arr)

    for i in range(1, size):
        if arr[i] < arr[i - 1]:
            return False

    return True


def insert_at(arr, size, index, value):
    if size == len(arr):
        raise OverflowError

    if index < 0 or index > size:
        raise IndexError

    for i in range(size, index, -1):
        arr[i] = arr[i - 1]

    arr[index] = value

    return size + 1


def remove_at(arr, size, index):
    if index < 0 or index >= size:
        raise IndexError

    value = arr[index]

    for i in range(index, size - 1):
        arr[i] = arr[i + 1]

    arr[size - 1] = None

    return value


def reverse_in_place(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        temp = arr[left]
        arr[left] = arr[right]
        arr[right] = temp

        left += 1
        right -= 1


def rotate_left(arr, k):
    n = len(arr)

    if n == 0:
        return

    k = k % n

    def reverse(start, end):
        while start < end:
            temp = arr[start]
            arr[start] = arr[end]
            arr[end] = temp

            start += 1
            end -= 1

    reverse(0, k - 1)
    reverse(k, n - 1)
    reverse(0, n - 1)


def resized(arr, new_length):
    result = Array(new_length)

    for i in range(min(len(arr), new_length)):
        result[i] = arr[i]

    return result


def merge_sorted(a, b):
    result = Array(len(a) + len(b))

    i = 0
    j = 0
    k = 0

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result[k] = a[i]
            i += 1
        else:
            result[k] = b[j]
            j += 1

        k += 1

    while i < len(a):
        result[k] = a[i]
        i += 1
        k += 1

    while j < len(b):
        result[k] = b[j]
        j += 1
        k += 1

    return result


def transpose_flat(arr, rows, cols):
    if len(arr) != rows * cols:
        raise ValueError

    result = Array(rows * cols)

    for r in range(cols):
        for c in range(rows):
            result[r * rows + c] = arr[c * cols + r]

    return result
