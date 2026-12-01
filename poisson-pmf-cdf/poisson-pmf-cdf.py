import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:

    def pmf(i :int):
        return (math.exp(-lam) * (lam ** i)) / math.factorial(i)


    pmf_val = pmf(k)
    cdf_val = sum(pmf(i) for i in range(k+1))
    return {"pmf": float(pmf_val), "cdf": float(cdf_val)}