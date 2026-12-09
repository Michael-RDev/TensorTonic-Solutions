import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    y_arr = np.array(y)

    if num_classes is None:
        num_classes = int(y_arr.max()) + 1 if y_arr.size > 0 else 0
    return np.eye(num_classes, dtype=int)[y_arr]