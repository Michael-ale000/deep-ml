def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    m = len(matrix)
    n = len(matrix[0])
    if mode =='column':
        means = [0]*n
        for i in range(n):
            sum=0
            for j in range(m):
                sum+=matrix[j][i]
            means[i] = sum/m
    else:
        means=[0]*m
        for i in range(m):
            sum=0
            for j in range(n):
                sum+=matrix[i][j]
            means[i] = sum/n  
    return means