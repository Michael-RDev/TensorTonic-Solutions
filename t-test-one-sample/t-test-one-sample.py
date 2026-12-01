import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    x_mean = np.mean(x, axis=0)
    x_std = np.std(x, ddof=1)

    return (x_mean - mu0) / (x_std / np.sqrt(len(x)))