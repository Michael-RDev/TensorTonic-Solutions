import numpy as np

def softmax(x: list) -> np.ndarray:
    arr = np.array(x, dtype=np.float64)

    shifted = arr - np.max(arr, axis=-1, keepdims=True)
    exp_vals = np.exp(shifted)
    return exp_vals / np.sum(exp_vals, axis=-1, keepdims=True)