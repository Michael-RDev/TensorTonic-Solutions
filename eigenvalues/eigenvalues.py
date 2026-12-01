import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    arr = np.array(matrix)
    eigen_v = np.linalg.eigvals(arr)
    real_eigen = np.sort(np.real(eigen_v).astype(float))
    return real_eigen