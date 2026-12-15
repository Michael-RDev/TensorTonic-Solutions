def autocorrelation(series: list, max_lag: int) -> list:
    n = len(series)
    if n == 0:
        raise ValueError("input series cannot be empty")
    if not (0 <= max_lag < n):
        raise ValueError(f"max_lag must be between 0 and {n - 1}, got {max_lag}")
    mean = sum(series) / n
    centerd_x = [x - mean for x in series]
    gamma_o = sum(x * x for x in centerd_x)
    
    if gamma_o == 0:
        return [1.0] + [0.0] * max_lag
        
    result = []
    for k in range(max_lag + 1):
        cov = sum(centerd_x[t] * centerd_x[t + k] for t in range(n - k))
        result.append(cov / gamma_o)
    return result
    