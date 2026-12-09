def target_encoding(categories: list, targets: list) -> list:
    if len(categories) != len(targets):
        raise ValueError("cats and targets are not same length")
    if not categories:
        return []

    sums = {}
    counts = {}
    
    for cat, target in zip(categories, targets):
        sums[cat] = sums.get(cat, 0.0) + target
        counts[cat] = counts.get(cat, 0.0) + 1

    means = {cat: sums[cat] / counts[cat] for cat in sums}

    return [means[cat] for cat in categories]