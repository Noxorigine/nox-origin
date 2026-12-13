def solve(xs, k):
    cnt = {}
    total = 0
    for x in xs:
        need = k - x
        total += cnt.get(need, 0)
        cnt[x] = cnt.get(x, 0) + 1
    return total
