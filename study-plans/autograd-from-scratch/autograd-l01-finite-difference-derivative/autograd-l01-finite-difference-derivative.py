import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    coeffs = np.asarray(coefficients, dtype=np.float64)
    x_val = np.float64(x)
    h_val = np.float64(h)

    f_x = np.polynomial.polynomial.polyval(x_val, coeffs)
    f_x_plus_h = np.polynomial.polynomial.polyval(x_val + h_val, coeffs)

    slope = (f_x_plus_h - f_x) / h

    return (float(f_x), float(f_x_plus_h), float(slope))