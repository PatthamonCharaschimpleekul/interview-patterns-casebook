def brute_force(names, typed):
    answers = []
    for prefix in typed:
        matches = [name for name in names if name.startswith(prefix)]
        answers.append(sorted(matches)[:3])
    return answers


def suggest(names, typed):
    root = {"next": {}, "top": []}
    for name in sorted(names):
        node = root
        if len(node["top"]) < 3:
            node["top"].append(name)
        for letter in name:
            node = node["next"].setdefault(letter, {"next": {}, "top": []})
            if len(node["top"]) < 3:
                node["top"].append(name)
    answers = []
    for prefix in typed:
        node = root
        for letter in prefix:
            node = node["next"].get(letter)
            if node is None:
                break
        answers.append(list(node["top"]) if node else [])
    return answers


def count_with_prefix(names, typed):
    root = {"next": {}, "count": 0}
    for name in names:
        node = root
        node["count"] += 1
        for letter in name:
            node = node["next"].setdefault(letter, {"next": {}, "count": 0})
            node["count"] += 1
    counts = []
    for prefix in typed:
        node = root
        for letter in prefix:
            node = node["next"].get(letter)
            if node is None:
                break
        counts.append(node["count"] if node else 0)
    return counts


def shortest_labels(names):
    root = {"next": {}, "count": 0}
    for name in names:
        node = root
        for letter in name:
            node = node["next"].setdefault(letter, {"next": {}, "count": 0})
            node["count"] += 1
    labels = []
    for name in names:
        node = root
        label = name
        for i, letter in enumerate(name):
            node = node["next"][letter]
            if node["count"] == 1:
                label = name[:i + 1]
                break
        labels.append(label)
    return labels
