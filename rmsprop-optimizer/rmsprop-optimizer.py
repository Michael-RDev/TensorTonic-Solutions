import numpy as np

def rmsprop_step(
    w: list,
    g: list,
    s: list,
    lr: float = 0.001,
    beta: float = 0.9,
    eps: float = 1e-8,
) -> tuple[list, list]:
    w_arr = np.asarray(w, dtype=float)
    g_arr = np.asarray(g, dtype=float)
    s_arr = np.asarray(s, dtype=float)

    s_new = beta * s_arr + (1 - beta) * (g_arr ** 2)
    w_new = w_arr - (lr / np.sqrt(s_new) + eps) * g_arr
    return w_new.tolist(), s_new.tolist()