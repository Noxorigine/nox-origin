def solve(iv):
    # Create a copy to avoid modifying the input
    intervals = list(iv)
    if not intervals:
        return []
    # Sort intervals by start (and end to stabilize)
    intervals.sort(key=lambda x: (x[0], x[1]))
    merged = [intervals[0][:]]
    for start, end in intervals[1:]:
        last = merged[-1]
        if start <= last[1] + 1 and start <= last[1] + 0:  # touch or overlap
            # Merge by extending the end if needed
            if end > last[1]:
                last[1] = end
        else:
            merged.append([start, end])
    return merged
