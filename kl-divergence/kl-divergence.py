import numpy as np

def kl_divergence(p: list, q: list, eps: float = 1e-12) -> float:
    p_arr = np.asarray(p, dtype=float)
    q_arr = np.asarray(q, dtype=float)

    mask = p_arr > 0
    p_pos = p_arr[mask]
    q_pos = np.maximum(q_arr[mask], eps)
    return  float(np.sum(p_pos * np.log(p_pos / q_pos)))