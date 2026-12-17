def solve(xs):
    # Make a copy to avoid modifying the input
    arr = xs[:]
    n = len(arr)
    if n < 2:
        return sorted(arr)
    # Find the first index i from the right such that arr[i] < arr[i+1]
    i = n - 2
    while i >= 0 and arr[i] >= arr[i + 1]:
        i -= 1
    if i == -1:
        # xs is the highest permutation
        return sorted(arr)
    # Find the smallest element greater than arr[i] to the right of i
    j = n - 1
    while arr[j] <= arr[i]:
        j -= 1
    # Swap them
    arr[i], arr[j] = arr[j], arr[i]
    # Reverse the suffix starting at i+1
    arr[i + 1:] = reversed(arr[i + 1:])
    return arr
