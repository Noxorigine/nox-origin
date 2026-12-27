def solve(xs):
    n = len(xs)
    if n < 2:
        return xs[:]
    # Find the pivot
    i = n - 2
    while i >= 0 and xs[i] >= xs[i + 1]:
        i -= 1
    if i == -1:
        return sorted(xs)
    # Find the rightmost successor to pivot
    j = n - 1
    while xs[j] <= xs[i]:
        j -= 1
    # Build the result list
    result = xs[:i] + [xs[j]] + xs[i+1:j][::-1] + [xs[i]] + xs[j+1:][::-1]
    return result
