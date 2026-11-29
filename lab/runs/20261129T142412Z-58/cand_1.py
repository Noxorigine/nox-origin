def solve(xs):
    # Kadane for maximum subarray sum
    max_ending = max_sofar = xs[0]
    for x in xs[1:]:
        max_ending = x if max_ending < 0 else max_ending + x
        if max_ending > max_sofar:
            max_sofar = max_ending

    # Kadane for minimum subarray sum
    min_ending = min_sofar = xs[0]
    for x in xs[1:]:
        min_ending = x if min_ending > 0 else min_ending + x
        if min_ending < min_sofar:
            min_sofar = min_ending

    total = sum(xs)
    # If all numbers are negative, max_wrap would be zero which is invalid;
    # in that case, the answer is max_sofar (the largest (least negative) element)
    if min_sofar == total:
        return max_sofar
    max_wrap = total - min_sofar
    return max_sofar if max_sofar > max_wrap else max_wrap
