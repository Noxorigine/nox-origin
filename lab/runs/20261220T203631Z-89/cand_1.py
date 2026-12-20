def solve(xs):
    n = len(xs)
    # Find the first index i from the right such that xs[i] < xs[i+1]
    i = n - 2
    while i >= 0 and xs[i] >= xs[i + 1]:
        i -= 1
    if i == -1:
        # xs is the highest permutation
        return sorted(xs)
    # Find the smallest element greater than xs[i] to the right of i
    j = n - 1
    while xs[j] <= xs[i]:
        j -= 1
    # Build the next permutation
    new = xs[:i] + [xs[j]] + xs[i+1:j] + [xs[i]] + xs[j+1:]
    # Reverse the suffix after position i+1 (which is now at index i+2)
    suffix_start = i + 2
    new[suffix_start:] = reversed(new[suffix_start:])
    return new
