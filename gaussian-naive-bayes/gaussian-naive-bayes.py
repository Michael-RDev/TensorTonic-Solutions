import math
from collections import defaultdict

def gaussian_naive_bayes(X_train: list, y_train: list, X_test: list) -> list:
    n_samples = len(X_train)
    n_features = len(X_train[0])
    eps = 1e-9
    two_pi = 2.0 * math.pi

    grouped = defaultdict(list)
    for row, label in zip(X_train, y_train):
        grouped[label].append(row)

    # log_prob = log(P(c)) - 0.5 * sum_j(log(2 * pi * var_cj))
    model = []
    for c in sorted(grouped.keys()):
        rows = grouped[c]
        n_c = len(rows)
        log_prior = math.log(n_c / n_samples)

        means = [0.0] * n_features
        inv_two_vars = [0.0] * n_features
        log_norm_sum = 0.0

        for j in range(n_features):
            mean_j = sum(r[j] for r in rows) / n_c
            var_j = sum((r[j] - mean_j) ** 2 for r in rows) / n_c + eps

            means[j] = mean_j
            inv_two_vars[j] = 0.5 / var_j
            log_norm_sum += math.log(two_pi * var_j)

        base_log_prob = log_prior - 0.5 * log_norm_sum
        model.append((int(c), base_log_prob, means, inv_two_vars))

    # Predict: argmax_c log P(c | x)
    predictions = []
    for x in X_test:
        best_class = None
        best_score = -math.inf

        for c, base_log_prob, means, inv_two_vars in model:
            score = base_log_prob
            for j in range(n_features):
                diff = x[j] - means[j]
                score -= diff * diff * inv_two_vars[j]

            if score > best_score:
                best_score = score
                best_class = c

        predictions.append(best_class)

    return predictions