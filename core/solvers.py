from core.utils import load_all_data
import numpy as np


def return_pwf_estimates(target_depth):
    datasets = load_all_data()
    d1 = datasets["0.75"]

    md = min(d1["MeasuredDepth"], key=lambda x: abs(x - target_depth))
    md_index = d1.index[d1["MeasuredDepth"] == md]

    p_estimates = []
    for val in ["0.75", "0.8", "0.84", "0.9", "1.0"]:
        ds = datasets[f'{val}']
        p_estimates.append(ds.loc[md_index, "Pressure"].item())

    return p_estimates

def fit_polynomial(x_vals, y_vals, degree=4):
    x = np.array(x_vals, dtype=float)
    y = np.array(y_vals, dtype=float)

    coeffs = np.polyfit(x, y, degree)
    poly = np.poly1d(coeffs)

    return poly

