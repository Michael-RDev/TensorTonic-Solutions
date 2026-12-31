import numpy as np


def roc_curve(y_true: list, y_score: list) -> dict:
  y_true = np.asarray(y_true)
  y_score = np.asarray(y_score, dtype=float)

  desc_score_indices = np.argsort(y_score)[::-1]
  y_score_sorted = y_score[desc_score_indices]
  y_true_sorted = y_true[desc_score_indices]
  distinct_value_indices = np.where(np.diff(y_score_sorted) != 0)[0]
  threshold_idxs = np.r_[distinct_value_indices, y_true_sorted.size - 1]

  tps = np.cumsum(y_true_sorted)[threshold_idxs]
  fps = (1 + threshold_idxs) - tps

  tps = np.r_[0.0, tps]
  fps = np.r_[0.0, fps]
  thresholds = np.r_[np.inf, y_score_sorted[threshold_idxs]]

  tpr = tps / tps[-1]
  fpr = fps / fps[-1]
  return {"fpr": fpr, "tpr": tpr, "thresholds": thresholds}