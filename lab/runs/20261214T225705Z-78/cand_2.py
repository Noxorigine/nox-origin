def solve(xs):
    # Helper function to merge two sorted lists
    def merge(left, right):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        # Append any remaining elements
        if i < len(left):
            merged.extend(left[i:])
        if j < len(right):
            merged.extend(right[j:])
        return merged

    # Recursive mergesort
    def mergesort(arr):
        n = len(arr)
        if n <= 1:
            return arr[:]  # return a shallow copy
        mid = n // 2
        left = mergesort(arr[:mid])
        right = mergesort(arr[mid:])
        return merge(left, right)

    # Ensure original list is not modified
    return mergesort(xs)
