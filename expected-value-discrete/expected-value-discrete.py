import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    x_arr, p_arr = np.array(x), np.array(p)
    return float(np.dot(x_arr, p_arr))