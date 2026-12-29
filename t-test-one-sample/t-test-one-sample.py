import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    n = x.shape[0]
    x_bar = np.mean(x)
    s = np.sqrt(np.sum((x - x_bar) ** 2) / (n - 1))

    if (s == 0) and (x_bar == mu0):
        return 0
    elif (s == 0) and (x_bar != mu0):
        return np.inf
    else:
        return (x_bar - mu0) / (s / np.sqrt(n))
        