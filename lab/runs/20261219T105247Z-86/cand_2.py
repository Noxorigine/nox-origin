def solve(xs):
    total = 0
    max_ending = max_sum = xs[0]
    min_ending = min_sum = xs[0]
    for x in xs:
        total += x
        max_ending = x if max_ending < 0 else max_ending + x
        if max_ending > max_sum:
            max_sum = max_ending
        min_ending = x if min_ending > 0 else min_ending + x
        if min_ending < min_sum:
            min_sum = min_ending
    if max_sum < 0:
        return max_sum
    circular = total - min_sum
    return max_sum if max_sum >= circular else circular
