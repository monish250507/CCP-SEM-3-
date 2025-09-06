import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def pad_vector(keys: list, values: dict) -> np.ndarray:
    """
    Convert a dictionary of values into a fixed-length vector
    following the order of `keys`.

    Args:
        keys (list): Ordered list of feature keys
        values (dict): Mapping of feature -> value

    Returns:
        np.ndarray: Vector of values aligned with keys
    """
    return np.array([values.get(k, 0.0) for k in keys], dtype=float)

def cosine_score(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """
    Compute cosine similarity score between two vectors.

    Args:
        vec1 (np.ndarray): First vector
        vec2 (np.ndarray): Second vector

    Returns:
        float: Cosine similarity between vec1 and vec2
    """
    if np.allclose(vec1, 0) or np.allclose(vec2, 0):
        return 0.0
    return float(cosine_similarity([vec1], [vec2])[0, 0])
