def solve(xs):
    n = len(xs)
    if n == 0:
        return []
    # Find the pivot
    i = n - 2
    while i >= 0 and xs[i] >= xs[i + 1]:
        i -= 1
    if i == -1:
        # Already the highest permutation
        return sorted(xs)
    # Find rightmost successor to pivot
    j = n - 1
    while xs[j] <= xs[i]:
        j -= 1
    # Build the result without modifying xs
    result = xs[:i] + [xs[j]] + xs[i + 1:j] + [xs[i]] + xs[j + 1:]
    # Reverse the suffix after position i
    result[i + 1:] = reversed(result[i + 1:])
    return result
