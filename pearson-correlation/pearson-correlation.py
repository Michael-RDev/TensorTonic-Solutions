import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    x_arr = np.array(X)
    n, d = x_arr.shape

    x_centered = x_arr - np.mean(x_arr, axis=0)
    cov_matrix = (x_centered.T @ x_centered) / (n -1)
    std_dev = np.sqrt(np.diag(cov_matrix))
    std_outer = np.outer(std_dev, std_dev)

    with np.errstate(divide="ignore", invalid="ignore"):
         corr_matrix = np.where(std_outer == 0, np.nan, cov_matrix / std_outer)
    corr_matrix = np.clip(corr_matrix, -1.0, 1.0)

    return corr_matrix
    
    
    