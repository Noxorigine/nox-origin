def solve(xs):
    n = len(xs)
    # Find the first index i from the right where xs[i] < xs[i+1]
    i = n - 2
    while i >= 0 and xs[i] >= xs[i + 1]:
        i -= 1
    if i == -1:
        # xs is the last permutation
        return sorted(xs)
    # Find the smallest element greater than xs[i] to the right
    j = n - 1
    while xs[j] <= xs[i]:
        j -= 1
    # Build the next permutation without modifying xs
    prefix = xs[:i]                # unchanged part before i
    pivot = xs[j]                  # element to swap with xs[i]
    # Elements after i, replace xs[i] with pivot and sort the rest
    suffix = list(xs[i+1:])        # copy of the tail
    suffix.remove(pivot)           # remove the pivot from the tail
    suffix.append(xs[i])           # put the old pivot (xs[i]) into the tail
    suffix.sort()                  # sort to get the smallest order
    return prefix + [pivot] + suffix
