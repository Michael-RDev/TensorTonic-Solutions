import numpy as np

def nesterov_momentum_step(w: list, v: list, grad: list, lr: float = 0.01, momentum: float = 0.9) -> dict:
    w_arr, v_arr, grad = np.array(w), np.array(v), np.array(grad)

    new_v = momentum * v_arr + lr * grad
    new_w = w_arr - new_v
    return {
        "new_w": new_w,
        "new_v": new_v
    } 
    