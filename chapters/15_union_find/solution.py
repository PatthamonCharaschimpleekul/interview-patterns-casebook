def brute_force(count, routes):
    if count <= 1:
        return 0
    neighbours = [[] for _ in range(count)]
    for used, (a, b) in enumerate(routes, start=1):
        neighbours[a].append(b)
        neighbours[b].append(a)
        reached = {0}
        stack = [0]
        while stack:
            for city in neighbours[stack.pop()]:
                if city not in reached:
                    reached.add(city)
                    stack.append(city)
        if len(reached) == count:
            return used
    return -1


def find(parent, item):
    while parent[item] != item:
        parent[item] = parent[parent[item]]
        item = parent[item]
    return item


def union(parent, size, a, b):
    a, b = find(parent, a), find(parent, b)
    if a == b:
        return False
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    return True


def routes_until_connected(count, routes):
    if count <= 1:
        return 0
    parent = list(range(count))
    size = [1] * count
    groups = count
    for used, (a, b) in enumerate(routes, start=1):
        if union(parent, size, a, b):
            groups -= 1
            if groups == 1:
                return used
    return -1


def first_redundant(count, routes):
    parent = list(range(count))
    size = [1] * count
    for a, b in routes:
        if not union(parent, size, a, b):
            return a, b
    return None


def merge_accounts(accounts):
    parent = list(range(len(accounts)))
    size = [1] * len(accounts)
    owner = {}
    for i, emails in enumerate(accounts):
        for email in emails:
            if email in owner:
                union(parent, size, i, owner[email])
            else:
                owner[email] = i
    people = {}
    for email, i in owner.items():
        people.setdefault(find(parent, i), []).append(email)
    return sorted(sorted(emails) for emails in people.values())
