def solve(xs):
    total = 0
    max_ending = max_sofar = xs[0]
    min_ending = min_sofar = xs[0]
    for i, x in enumerate(xs):
        total += x
        if i:
            max_ending = max(x, max_ending + x)
            max_sofar = max(max_sofar, max_ending)
            min_ending = min(x, min_ending + x)
            min_sofar = min(min_sofar, min_ending)
    if total == min_sofar:
        return max_sofar
    return max(max_sofar, total - min_sofar)
