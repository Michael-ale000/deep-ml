def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    m=len(a)
    n=len(a[0])
    p=len(b[0])
    c = [[0]*p for _ in range(m)]
    if len(a[0]) != len(b):
        return -1
    else:
        for i in range(m):
            for j in range(p):
                for k in range(n):
                    c[i][j] += a[i][k]*b[k][j]
    return c