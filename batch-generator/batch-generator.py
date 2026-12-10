import numpy as np

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    x_arr, y_arr = np.array(X), np.array(y)

    n_samples = len(x_arr)
    rng = np.random.default_rng(seed)
    indicies = rng.permutation(n_samples)

    limits = n_samples - (n_samples % batch_size) if drop_last else n_samples

    for start in range(0, limits, batch_size):
        batch_idx = indicies[start:start+batch_size]
        yield x_arr[batch_idx], y_arr[batch_idx]