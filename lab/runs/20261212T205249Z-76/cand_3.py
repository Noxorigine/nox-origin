def solve(iv):
    # Create a sorted copy of the intervals by their start points
    intervals = sorted(iv, key=lambda x: x[0])
    merged = []
    for a, b in intervals:
        if not merged:
            merged.append([a, b])
        else:
            prev_a, prev_b = merged[-1]
            if a <= prev_b:  # overlap or touch
                merged[-1][1] = max(prev_b, b)
            else:
                merged.append([a, b])
    return merged
