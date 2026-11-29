def solve(xs):
    # Compute maximum subarray sum using Kadane's algorithm
    max_ending = max_sofar = xs[0]
    for v in xs[1:]:
        max_ending = v if max_ending < 0 else max_ending + v
        if max_ending > max_sofar:
            max_sofar = max_ending

    # Compute minimum subarray sum (for circular case)
    min_ending = min_sofar = xs[0]
    for v in xs[1:]:
        min_ending = v if min_ending > 0 else min_ending + v
        if min_ending < min_sofar:
            min_sofar = min_ending

    total = sum(xs)

    # If all numbers are negative, max_sofar is the answer
    if max_sofar < 0:
        return max_sofar

    # Otherwise, best is max of non-wrapping and wrapping subarrays
    return max(max_sofar, total - min_sofar)
