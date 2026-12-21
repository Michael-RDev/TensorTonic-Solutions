import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    preds = np.asarray(y_pred, dtype=np.float64)
    targets = np.asarray(y_true, dtype=np.int64)

    eps = 1e-15
    preds = np.clip(preds, eps, 1.0 - eps)

    correct_class = preds[np.arange(len(targets)), targets]
    return float(-np.mean(np.log(correct_class)))