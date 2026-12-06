from __future__ import annotations


def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")

    if n == 0:
        return 1

    return n * factorial(n - 1)


def sum_digits(n):
    if n == 0:
        return 0

    return n % 10 + sum_digits(n // 10)


def gcd(a, b):
    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return gcd(b, a % b)


def power(base, exponent):
    if exponent < 0:
        raise ValueError("exponent must be non-negative")

    if exponent == 0:
        return 1

    half = power(base, exponent // 2)

    if exponent % 2 == 0:
        return half * half

    return base * half * half


def reverse_string(text):
    if len(text) <= 1:
        return text

    return reverse_string(text[1:]) + text[0]


def is_palindrome(text):
    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])


def flatten(nested):
    if nested == []:
        return []

    first = nested[0]
    rest = nested[1:]

    if isinstance(first, list):
        return flatten(first) + flatten(rest)

    return [first] + flatten(rest)


def merge_sorted(left, right):
    if not left:
        return right

    if not right:
        return left

    if left[0] <= right[0]:
        return [left[0]] + merge_sorted(left[1:], right)

    return [right[0]] + merge_sorted(left, right[1:])


def hanoi(n, source="A", target="C", spare="B"):
    if n <= 0:
        return []

    if n == 1:
        return [(source, target)]

    return (
        hanoi(n - 1, source, spare, target)
        + [(source, target)]
        + hanoi(n - 1, spare, target, source)
    )


def subsets(items):
    if not items:
        return [[]]

    first = items[0]
    rest = subsets(items[1:])

    with_first = [[first] + subset for subset in rest]

    return rest + with_first


def permutations(items):
    if not items:
        return [[]]

    result = []

    for i in range(len(items)):
        current = items[i]
        rest = items[:i] + items[i + 1:]

        for perm in permutations(rest):
            result.append([current] + perm)

    return result
