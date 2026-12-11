def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    # Your code here
    A_inv = [[0]*2 for _ in range(2)]
    det = matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]
    if det==0:
        return None
    else:
        A_inv[0][0] = matrix[1][1]/det
        A_inv[1][1] = matrix[0][0]/det
        A_inv[0][1] = (-matrix[0][1])/det
        A_inv[1][0] = (-matrix[1][0])/det
    return A_inv
    pass