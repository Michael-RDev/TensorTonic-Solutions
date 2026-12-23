import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    X_arr = np.asarray(X, dtype=float)
    y_arr = np.asarray(y, dtype=float)

    w = np.linalg.pinv(X_arr.T @ X_arr) @ X_arr.T @ y_arr
    return w.tolist()