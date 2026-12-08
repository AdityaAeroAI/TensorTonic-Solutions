import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    v = np.transpose(v)
    result = np.linalg.norm(v, ord = 2, axis = 0)
    return result
    pass