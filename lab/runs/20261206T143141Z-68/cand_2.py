def solve(xs):
    n = len(xs)
    # Find the longest non-increasing suffix
    i = n - 2
    while i >= 0 and xs[i] >= xs[i + 1]:
        i -= 1
    # If the entire list is non-increasing, return sorted list
    if i == -1:
        return sorted(xs)
    # Find rightmost successor to pivot in the suffix
    j = n - 1
    while xs[j] <= xs[i]:
        j -= 1
    # Create new list with swapped pivot and successor
    res = xs[:]
    res[i], res[j] = res[j], res[i]
    # Reverse the suffix
    res[i + 1:] = reversed(res[i + 1:])
    return res
