def solve(xs):
    n = len(xs)
    if n < 2:
        return xs[:]  # copy
    # Find the first index i from the right where xs[i] < xs[i+1]
    i = n - 2
    while i >= 0 and xs[i] >= xs[i + 1]:
        i -= 1
    if i == -1:
        # xs is the highest permutation
        return sorted(xs)
    # Find the smallest element greater than xs[i] to the right
    j = n - 1
    while xs[j] <= xs[i]:
        j -= 1
    # Build the result
    result = xs[:i] + [xs[j]] + xs[i + 1:j] + [xs[i]] + xs[j + 1:]
    # Reverse the suffix after position i+1 (which is now from i+2 onward)
    result[i + 2:] = reversed(result[i + 2:])
    return result
