def brute_force(closures):
    merged = [list(c) for c in closures]
    changed = True
    while changed:
        changed = False
        for i in range(len(merged)):
            for j in range(i + 1, len(merged)):
                a, b = merged[i], merged[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    merged[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    del merged[j]
                    changed = True
                    break
            if changed:
                break
    return sorted(tuple(c) for c in merged)


def merge_closures(closures):
    merged = []
    for start, end in sorted(closures):
        if merged and start <= merged[-1][1]:
            last_start, last_end = merged[-1]
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged


def most_bookings(requests):
    accepted = 0
    free_from = float("-inf")
    for start, end in sorted(requests, key=lambda r: r[1]):
        if start >= free_from:
            accepted += 1
            free_from = end
    return accepted


def open_gaps(closures, season_start, season_end):
    gaps = []
    cursor = season_start
    for start, end in merge_closures(closures):
        if start > cursor:
            gaps.append((cursor, min(start, season_end)))
        cursor = max(cursor, end)
        if cursor >= season_end:
            break
    if cursor < season_end:
        gaps.append((cursor, season_end))
    return gaps
