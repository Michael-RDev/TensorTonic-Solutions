import numpy as np

def knn_distance(X_train: list, X_test: list, k: int) -> np.ndarray:
    X_tr = np.asarray(X_train, dtype=float)
    X_te = np.asarray(X_test, dtype=float)

    if X_tr.ndim == 1:
        X_tr = X_tr[:, np.newaxis]
    if X_te.ndim == 1:
        X_te = X_te[:, np.newaxis]

    diff = X_te[:, np.newaxis, :] - X_tr[np.newaxis, :, :]
    dists = np.linalg.norm(diff, axis=2)

    n_train = X_tr.shape[0]
    k_nearest_indices = np.argsort(dists, axis=1, kind='stable')[:, :k]

    if k > n_train:
        pad_width = k - n_train
        k_nearest_indices = np.pad(
            k_nearest_indices,
            pad_width=((0, 0), (0, pad_width)),
            mode='constant',
            constant_values=-1
        )

    return k_nearest_indices.astype(int)