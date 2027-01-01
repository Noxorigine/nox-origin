def solve(xs, k):
    seen = {}
    count = 0
    for x in xs:
        complement = k - x
        count += seen.get(complement, 0)
        seen[x] = seen.get(x, 0) + 1
    return count
