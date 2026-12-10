import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    # Write code here

    vector = np.asarray(v, dtype=float)
    norm = np.sqrt(np.sum(vector ** 2, axis=-1, keepdims=True), dtype=float)

    return np.divide(vector, norm, out=np.zeros_like(vector), where=norm != 0)
    