import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    return np.sqrt(np.sum((np.array(x) - np.array(y)) ** 2))