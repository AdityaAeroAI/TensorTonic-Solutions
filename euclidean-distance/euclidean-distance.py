import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    x = np.array(x, dtype = float)
    y = np.array(y, dtype = float)

    difference = x - y
    return float(np.sqrt(np.sum(difference ** 2)))
    pass