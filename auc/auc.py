import numpy as np

def auc(fpr: list, tpr: list) -> float:
    x = np.asarray(fpr, dtype=float)
    y = np.asarray(tpr, dtype=float)

    widths = x[1:] - x[:-1]
    avg_heights = (y[:-1] + y[1:]) / 2.0
    return float(np.sum(widths * avg_heights))