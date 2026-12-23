import numpy as np


def ridge_regression(X: list, y: list, lam: float) -> list:
    X_arr = np.asarray(X, dtype=float)
    y_arr = np.asarray(y, dtype=float)

    n_features = X_arr.shape[1]
    identity = np.eye(n_features)
    
    A = X_arr.T @ X_arr + lam * identity
    b = X_arr.T @ y_arr
    w = np.linalg.solve(A, b)
    return w.tolist()