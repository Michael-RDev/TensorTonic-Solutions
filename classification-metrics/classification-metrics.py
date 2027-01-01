import numpy as np

def classification_metrics(
    y_true: list[int],
    y_pred: list[int],
    average: str = "micro",
    pos_label: int = 1,
) -> dict:
    y_t = np.asarray(y_true)
    y_p = np.asarray(y_pred)

    accuracy = float(np.mean(y_t == y_p))

    def safe_div(num: float, den: float) -> float:
        return float(num / den) if den != 0 else 0.0

    def compute_prf(tp: float, fp: float, fn: float) -> tuple[float, float, float]:
        p = safe_div(tp, tp + fp)
        r = safe_div(tp, tp + fn)
        f1 = safe_div(2.0 * p * r, p + r)
        return p, r, f1
    classes = np.unique(np.concatenate([y_t, y_p]))

    if average == "binary":
        tp = float(np.sum((y_t == pos_label) & (y_p == pos_label)))
        fp = float(np.sum((y_t != pos_label) & (y_p == pos_label)))
        fn = float(np.sum((y_t == pos_label) & (y_p != pos_label)))
        precision, recall, f1 = compute_prf(tp, fp, fn)

    elif average == "micro":
        tp_sum = fp_sum = fn_sum = 0.0
        for c in classes:
            tp_sum += float(np.sum((y_t == c) & (y_p == c)))
            fp_sum += float(np.sum((y_t != c) & (y_p == c)))
            fn_sum += float(np.sum((y_t == c) & (y_p != c)))
        precision, recall, f1 = compute_prf(tp_sum, fp_sum, fn_sum)

    elif average == "macro":
        ps, rs, f1s = [], [], []
        for c in classes:
            tp = float(np.sum((y_t == c) & (y_p == c)))
            fp = float(np.sum((y_t != c) & (y_p == c)))
            fn = float(np.sum((y_t == c) & (y_p != c)))
            p, r, f = compute_prf(tp, fp, fn)
            ps.append(p)
            rs.append(r)
            f1s.append(f)
        precision = float(np.mean(ps))
        recall = float(np.mean(rs))
        f1 = float(np.mean(f1s))

    elif average == "weighted":
        supports = []
        ps, rs, f1s = [], [], []
        for c in classes:
            support = float(np.sum(y_t == c))
            tp = float(np.sum((y_t == c) & (y_p == c)))
            fp = float(np.sum((y_t != c) & (y_p == c)))
            fn = float(np.sum((y_t == c) & (y_p != c)))
            p, r, f = compute_prf(tp, fp, fn)
            supports.append(support)
            ps.append(p)
            rs.append(r)
            f1s.append(f)
        total_support = sum(supports)
        precision = safe_div(sum(p * s for p, s in zip(ps, supports)), total_support)
        recall = safe_div(sum(r * s for r, s in zip(rs, supports)), total_support)
        f1 = safe_div(sum(f * s for f, s in zip(f1s, supports)), total_support)

    else:
        raise ValueError(f"Unsupported average mode: {average}")

    #this code took so long 
    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }