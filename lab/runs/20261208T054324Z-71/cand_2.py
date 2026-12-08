def solve(xs):
    # Make a copy to avoid modifying the original list
    arr = list(xs)

    # Implement merge sort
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

    def mergesort(lst):
        n = len(lst)
        if n <= 1:
            return lst[:]
        mid = n // 2
        left = mergesort(lst[:mid])
        right = mergesort(lst[mid:])
        return merge(left, right)

    return mergesort(arr)
