import numpy as np


def stratified_split(
    X: list, y: list, test_size: float = 0.2, seed: int = 42
) -> dict:
  X, y = np.array(X), np.array(y)
  if len(X) != len(y):
    raise ValueError("X and y must have the same length.")
  if not (0.0 < test_size < 1.0):
    raise ValueError("test_size must be strictly between 0.0 and 1.0")

  rng = np.random.default_rng(seed)

  train_indices = []
  test_indices = []

  # np.unique returns sorted unique labels in ascending order
  for label in np.unique(y):
    indices = np.flatnonzero(y == label)
    shuffled = rng.permutation(indices)

    n_test = int(round(len(shuffled) * test_size))
    if len(shuffled) > 1:
      n_test = min(n_test, len(shuffled) - 1)

    test_indices.extend(shuffled[:n_test])
    train_indices.extend(shuffled[n_test:])

  train_indices = np.sort(np.array(train_indices, dtype=int))
  test_indices = np.sort(np.array(test_indices, dtype=int))

  return {
      "X_train": X[train_indices],
      "X_test": X[test_indices],
      "y_train": y[train_indices],
      "y_test": y[test_indices],
  }