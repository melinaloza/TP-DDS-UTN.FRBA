import numpy as np


def compare_embeddings(
    embedding_a: list[float],
    embedding_b: list[float]
) -> float:
    """
    Compare two embeddings using normalized cosine similarity.

    Args:
        embedding_a: First embedding as a list of floats.
        embedding_b: Second embedding as a list of floats.

    Returns:
        Similarity score between 0.0 and 1.0.

    Raises:
        ValueError: If embeddings are invalid, have different dimensions,
                    or contain only zeros.
    """

    # Convert the input lists to NumPy arrays for mathematical operations.
    embedding_a = np.asarray(embedding_a, dtype=np.float64)
    embedding_b = np.asarray(embedding_b, dtype=np.float64)

    # Ensure that both embeddings are one-dimensional.
    if embedding_a.ndim != 1 or embedding_b.ndim != 1:
        raise ValueError("Embeddings must be one-dimensional.")

    # Ensure that both embeddings have the same dimensions.
    if embedding_a.shape != embedding_b.shape:
        raise ValueError("Embeddings must have the same dimensions.")

    # Ensure that the embeddings are not empty.
    if embedding_a.size == 0:
        raise ValueError("Embeddings cannot be empty.")

    # Ensure that all embedding values are finite.
    if not np.all(np.isfinite(embedding_a)) or not np.all(np.isfinite(embedding_b)):
        raise ValueError("Embeddings must contain only finite values.")

    # Calculate the Euclidean norm of each embedding.
    norm_a = np.linalg.norm(embedding_a)
    norm_b = np.linalg.norm(embedding_b)

    # Prevent division by zero.
    if norm_a == 0.0 or norm_b == 0.0:
        raise ValueError("Cannot compare zero-vector embeddings.")

    # Calculate cosine similarity.
    cosine_similarity = np.dot(embedding_a, embedding_b) / (norm_a * norm_b)

    # Prevent floating-point errors from exceeding the mathematical range.
    cosine_similarity = np.clip(cosine_similarity, -1.0, 1.0)

    # Normalize the result to the interval [0, 1].
    similarity = (cosine_similarity + 1.0) / 2.0

    return float(similarity)
