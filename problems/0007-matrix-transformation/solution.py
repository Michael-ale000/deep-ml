import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    det_T = np.linalg.det(T)
    det_S = np.linalg.det(S)
    transformed_matrix=[[0]*2 for _ in range(2)]
    if det_S==0 or det_T == 0:
        return -1
    else:
        T_inv = np.linalg.inv(T)
        transformed_matrix = T_inv@A@S
    return transformed_matrix