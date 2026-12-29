import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype=float)
    n = x.shape[0]
    
    var = (np.sum((x - np.mean(x)) ** 2)) / (n - 1)
    stdev = np.sqrt(var)

    return {"variance": var, "standard_deviation": stdev}