def solve(iv):
    # Create a sorted copy of the intervals by their start point
    sorted_intervals = sorted(iv, key=lambda x: x[0])
    merged = []
    for interval in sorted_intervals:
        if not merged:
            merged.append([interval[0], interval[1]])
        else:
            last = merged[-1]
            # Check if current interval overlaps or touches the last merged interval
            if interval[0] <= last[1]:
                # Merge by extending the end if needed
                last[1] = max(last[1], interval[1])
            else:
                merged.append([interval[0], interval[1]])
    return merged
