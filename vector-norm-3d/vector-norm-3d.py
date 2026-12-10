import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    v = np.asarray(v)
    v = np.sum(v ** 2, axis=-1)
    return np.sqrt(v)
    