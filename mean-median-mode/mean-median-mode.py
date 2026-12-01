from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    mean = float(np.mean(x))
    medial = float(np.median(x))

    count = Counter(x)
    max_freq = max(count.values())
    mode = float(min(val for val, freq in count.items() if freq == max_freq))

    return {
        "mean": mean,
        "median": medial,
        "mode": mode
    }
    