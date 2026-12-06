
from __future__ import annotations

__all__ = [
    "fib_naive", "fib_memo", "fib_table",
    "grid_paths", "coin_change", "longest_common_subsequence",
    "edit_distance", "knapsack_01", "longest_increasing_subsequence",
]


def fib_naive(n):
    if n <= 1:
        return n

    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n, cache=None):
    if cache is None:
        cache = {}

    if n <= 1:
        return n

    if n in cache:
        return cache[n]

    cache[n] = fib_memo(n - 1, cache) + fib_memo(n - 2, cache)

    return cache[n]


def fib_table(n):
    if n <= 1:
        return n

    a = 0
    b = 1

    for i in range(2, n + 1):
        a, b = b, a + b

    return b


def grid_paths(rows, cols, blocked=()):
    if rows <= 0 or cols <= 0:
        return 0

    dp = []

    for r in range(rows):
        row = []
        for c in range(cols):
            row.append(0)
        dp.append(row)

    for r in range(rows):
        for c in range(cols):
            if (r, c) in blocked:
                dp[r][c] = 0
            elif r == 0 and c == 0:
                dp[r][c] = 1
            else:
                top = dp[r - 1][c] if r > 0 else 0
                left = dp[r][c - 1] if c > 0 else 0
                dp[r][c] = top + left

    return dp[rows - 1][cols - 1]


def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    choice = [-1] * (amount + 1)

    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                choice[i] = coin

    if dp[amount] == float("inf"):
        return -1

    result = []
    current = amount

    while current > 0:
        coin = choice[current]
        result.append(coin)
        current -= coin

    return result


def longest_common_subsequence(a, b):
    m = len(a)
    n = len(b)

    dp = []

    for i in range(m + 1):
        dp.append([0] * (n + 1))

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    result = []
    i = m
    j = n

    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    result.reverse()

    return result


def edit_distance(a, b):
    m = len(a)
    n = len(b)

    dp = []

    for i in range(m + 1):
        dp.append([0] * (n + 1))

    for i in range(m + 1):
        dp[i][0] = i

    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],
                    dp[i][j - 1],
                    dp[i - 1][j - 1]
                )

    return dp[m][n]


def knapsack_01(weights, values, capacity):
    n = len(weights)

    dp = []

    for i in range(n + 1):
        dp.append([0] * (capacity + 1))

    for i in range(1, n + 1):
        weight = weights[i - 1]
        value = values[i - 1]

        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]

            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    value + dp[i - 1][w - weight]
                )

    return dp[n][capacity]


def longest_increasing_subsequence(values):
    n = len(values)

    if n == 0:
        return 0

    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if values[j] < values[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)
