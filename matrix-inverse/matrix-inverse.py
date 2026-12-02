import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    A = np.array(A, dtype=np.float64, copy=True)
    n = A.shape[0]

    #[A|I]
    aug_matrix = np.hstack((A, np.eye(n, dtype=np.float64)))

    for i in range(n):
        piv_row = i + int(np.argmax(np.abs(aug_matrix[i:, i])))
        if np.abs(aug_matrix[piv_row, i]) < 1e-12:
            return None

        if piv_row != i:
            aug_matrix[[i, piv_row]] = aug_matrix[[piv_row, i]]

        aug_matrix[i] /= aug_matrix[i, i]

        mask = np.arange(n) != i
        aug_matrix[mask] -= aug_matrix[mask, i:i+1] * aug_matrix[i]
    return aug_matrix[:, n:]

    