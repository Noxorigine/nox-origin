def solve(xs):
    # Create a copy to avoid modifying the original list
    arr = xs[:]
    n = len(arr)
    # Find the first index i from the right such that arr[i] < arr[i+1]
    i = n - 2
    while i >= 0 and arr[i] >= arr[i + 1]:
        i -= 1
    if i == -1:
        # xs is the last permutation; return sorted ascending list
        return sorted(arr)
    # Find the smallest element greater than arr[i] to the right of i
    j = n - 1
    while arr[j] <= arr[i]:
        j -= 1
    # Swap arr[i] and arr[j]
    arr[i], arr[j] = arr[j], arr[i]
    # Reverse the suffix starting at i+1
    arr[i + 1:] = reversed(arr[i + 1:])
    return arr
