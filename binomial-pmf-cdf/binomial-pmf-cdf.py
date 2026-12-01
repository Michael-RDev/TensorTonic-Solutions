import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:

    def pmf(i:int):
        return math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))

    pmf_v = pmf(k)
    cdf_val = sum(pmf(i) for i in range(k+1))
    return {"pmf": pmf_v, "cdf": cdf_val}
        