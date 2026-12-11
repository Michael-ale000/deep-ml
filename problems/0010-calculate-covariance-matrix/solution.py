def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    m = len(vectors) # of rows or features or i
    n = len(vectors[0]) # of data
    covariance = [[0]*m for _ in range(m)]
    mean_i = [0]*m 
    for i in range(m):
        sum = 0
        for k in range(n):
            sum+=vectors[i][k]
        mean_i[i] = sum/n
    for i in range(m):
        for j in range(m):
            for k in range(n):
                covariance[i][j] += (vectors[i][k]-mean_i[i])*(vectors[j][k]-mean_i[j])
            
            covariance[i][j] /=(n-1)
    return covariance