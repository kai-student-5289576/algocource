def mult(a, b):
    m, l, n = len(a), len(b), len(b[0])
    c = [[0 for j in range(n)] for i in range(m)]
    for i in range(m):
        for j in range(n):
            for k in range(l):
                c[i][j] = c[i][j] + a[i][k] * b[k][j]
    return c


def show(matrix):
    for row in matrix:
        print(*row)

a = [[0, 1, 1], [1, 0, 2]]
b = [[2, 0], [1, 1], [0, 1]]

print('Matrix a:')
show(a)

print('Matrix b:')
show(b)

c = mult(a, b)

print('Multiplication')
show(c)