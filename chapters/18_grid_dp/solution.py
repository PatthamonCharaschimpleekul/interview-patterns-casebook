def brute_force(typed, city):
    if not typed or not city:
        return len(typed) + len(city)
    if typed[-1] == city[-1]:
        return brute_force(typed[:-1], city[:-1])
    return 1 + min(
        brute_force(typed[:-1], city),
        brute_force(typed, city[:-1]),
        brute_force(typed[:-1], city[:-1]),
    )


def edit_distance(typed, city):
    rows, cols = len(typed) + 1, len(city) + 1
    edits = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        edits[i][0] = i
    for j in range(cols):
        edits[0][j] = j
    for i in range(1, rows):
        for j in range(1, cols):
            if typed[i - 1] == city[j - 1]:
                edits[i][j] = edits[i - 1][j - 1]
            else:
                edits[i][j] = 1 + min(
                    edits[i - 1][j],
                    edits[i][j - 1],
                    edits[i - 1][j - 1],
                )
    return edits[-1][-1]


def longest_common(a, b):
    longest = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                longest[i][j] = longest[i - 1][j - 1] + 1
            else:
                longest[i][j] = max(longest[i - 1][j], longest[i][j - 1])
    return longest[-1][-1]


def best_packing(weights, values, limit):
    best = [0] * (limit + 1)
    for weight, value in zip(weights, values):
        for room in range(limit, weight - 1, -1):
            best[room] = max(best[room], best[room - weight] + value)
    return best[limit]
