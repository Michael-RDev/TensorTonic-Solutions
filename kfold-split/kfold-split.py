import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    if shuffle:
        rng = np.random.default_rng(seed)
        indicies = rng.permutation(N)
    else:
        indicies = np.arange(N)

    folds = np.array_split(indicies, k)
    splits = []
    for i in range(k):
        val_idx = folds[i]
        train_folds = folds[:i] + folds[i + 1:]
        train_idx = np.concatenate(train_folds)
        
        splits.append({
            "train_idx": train_idx,
            "val_idx": val_idx
        })
    return splits