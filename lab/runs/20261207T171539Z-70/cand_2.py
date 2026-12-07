def solve(xs, k):
    count = {}
    total = 0
    for x in xs:
        need = k - x
        total += count.get(need, 0)
        count[x] = count.get(x, 0) + 1
    return total
