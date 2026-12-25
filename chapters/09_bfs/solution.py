from collections import deque

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def brute_force(grid):
    if not grid:
        return -1
    rows, cols = len(grid), len(grid[0])
    best = [-1]

    def walk(r, c, moves, visited):
        if not (0 <= r < rows and 0 <= c < cols):
            return
        if grid[r][c] == "#" or (r, c) in visited:
            return
        if grid[r][c] == "E":
            if best[0] == -1 or moves < best[0]:
                best[0] = moves
            return
        for dr, dc in STEPS:
            walk(r + dr, c + dc, moves + 1, visited | {(r, c)})

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                walk(r, c, 0, frozenset())
    return best[0]


def fewest_moves(grid):
    if not grid:
        return -1
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    distance = {}
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                queue.append((r, c))
                distance[(r, c)] = 0
    while queue:
        r, c = queue.popleft()
        if grid[r][c] == "E":
            return distance[(r, c)]
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == "#" or (nr, nc) in distance:
                continue
            distance[(nr, nc)] = distance[(r, c)] + 1
            queue.append((nr, nc))
    return -1


def minutes_to_alert_all(grid):
    waiting = sum(row.count("o") for row in grid)
    queue = deque()
    seen = set()
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == "A":
                queue.append((r, c, 0))
                seen.add((r, c))
    latest = 0
    while queue:
        r, c, minute = queue.popleft()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
                continue
            if grid[nr][nc] == "o" and (nr, nc) not in seen:
                seen.add((nr, nc))
                waiting -= 1
                latest = minute + 1
                queue.append((nr, nc, minute + 1))
    return latest if waiting == 0 else -1


def count_islands(grid):
    seen = set()
    islands = 0
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell != "1" or (r, c) in seen:
                continue
            islands += 1
            seen.add((r, c))
            stack = [(r, c)]
            while stack:
                cr, cc = stack.pop()
                for dr, dc in STEPS:
                    nr, nc = cr + dr, cc + dc
                    if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
                        continue
                    if grid[nr][nc] == "1" and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
    return islands
