def solve(xs):
    # Kadane for maximum subarray sum
    max_ending = max_sofar = xs[0]
    # Kadane for minimum subarray sum
    min_ending = min_sofar = xs[0]
    total = xs[0]
    for v in xs[1:]:
        total += v
        max_ending = v if max_ending < 0 else max_ending + v
        if max_ending > max_sofar:
            max_sofar = max_ending
        min_ending = v if min_ending > 0 else min_ending + v
        if min_ending < min_sofar:
            min_sofar = min_ending
    # If all numbers are negative, max_sofar is the answer
    if max_sofar < 0:
        return max_sofar
    # Otherwise, consider wrap-around case
    wrap = total - min_sofar
    return max_sofar if max_sofar > wrap else wrap
