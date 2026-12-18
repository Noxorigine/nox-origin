def solve(xs):
    # Helper function to merge two sorted lists
    def merge(a, b):
        i = j = 0
        merged = []
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                merged.append(a[i])
                i += 1
            else:
                merged.append(b[j])
                j += 1
        if i < len(a):
            merged.extend(a[i:])
        if j < len(b):
            merged.extend(b[j:])
        return merged

    # Recursive mergesort
    n = len(xs)
    if n <= 1:
        return xs[:]  # return a shallow copy
    mid = n // 2
    left_sorted = solve(xs[:mid])
    right_sorted = solve(xs[mid:])
    return merge(left_sorted, right_sorted)
