def solve(iv):
    # Work on a copy to avoid modifying the original list
    intervals = sorted(iv, key=lambda x: (x[0], x[1]))
    merged = []
    for a, b in intervals:
        if not merged or a > merged[-1][1]:
            merged.append([a, b])
        else:
            # Overlap or touching: extend the last interval
            merged[-1][1] = max(merged[-1][1], b)
    return merged
