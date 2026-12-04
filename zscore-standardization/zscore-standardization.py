import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    x = np.array(X)
    x_mean = np.mean(x, axis=axis, keepdims=True)
    x_std = np.std(x, axis=axis, keepdims=True)
    safe_std = np.where(x_std < eps, 1.0, x_std)
    return (x - x_mean) / safe_std