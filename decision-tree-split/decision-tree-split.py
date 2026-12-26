from collections import Counter


def decision_tree_split(X: list, y: list) -> list:
    n_samples = len(X)
    n_features = len(X[0])

    def gini_impurity(counts: dict, total: int):
        if total == 0:
            return 0.0
        return 1.0 - sum((count / total) ** 2 for count in counts.values())

    total_counts = Counter(y)
    parent_gini = gini_impurity(total_counts, n_samples)

    best_gain = -1.0
    best_feature = -1
    best_threshold = float("inf")

    for feature_idx in range(n_features):
        sorted_vals = sorted(set(row[feature_idx] for row in X))
        if len(sorted_vals) < 2:
            continue
            
        pairs = sorted(zip((row[feature_idx] for row in X), y), key=lambda p: p[0])

        left_counts = Counter()
        right_counts = total_counts.copy()
        left_size = 0
        right_size = n_samples
        ptr = 0

        for i in range(len(sorted_vals) - 1):
            val = sorted_vals[i]
            threshold = (val + sorted_vals[i + 1]) / 2.0

            while ptr < n_samples and pairs[ptr][0] <= val:
                label = pairs[ptr][1]
                left_counts[label] += 1
                right_counts[label] -= 1
                if right_counts[label] == 0:
                    del right_counts[label]
                left_size += 1
                right_size -= 1
                ptr += 1

            weighted_gini = (
                (left_size / n_samples) * gini_impurity(left_counts, left_size)
                + (right_size / n_samples) * gini_impurity(right_counts, right_size)
            )
            gain = parent_gini - weighted_gini
            if gain > best_gain:
                best_gain = gain
                best_feature = feature_idx
                best_threshold = threshold

    return [best_feature, best_threshold]