import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=float)
    C = X - np.mean(X, axis=0)
    num = C.T @ C

    norms = np.sqrt(np.sum(C ** 2, axis=0))
    denom = np.outer(norms, norms)

    return num / denom
    