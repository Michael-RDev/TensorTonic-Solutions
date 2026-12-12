import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    arr = np.array(X)

    if strategy == "mean":
        agg_func = np.nanmean
    elif strategy == "median":
        agg_func = np.nanmedian
    else:
        raise ValueError("stratagy must be mean or median")


    with np.errstate(all='ignore'):
        fill_values = agg_func(arr, axis=0)

    fill_values = np.nan_to_num(fill_values, nan=0.0)

    nan_mask = np.isnan(arr)

    if arr.ndim == 1:
        arr[nan_mask] = fill_values
    else:
        col_indicies = np.where(nan_mask)[1]
        arr[nan_mask] = fill_values[col_indicies]

    return arr