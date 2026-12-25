from collections import Counter

def random_forest_vote(predictions: list) -> list:
    result = []
    for sample_votes in zip(*predictions):
        counts = Counter(sample_votes)
        majority_label = min(counts.keys(), key=lambda label: (-counts[label], label))
        result.append(int(majority_label))
    return result