def fill_matrix(a):

    m = len(a)
    n = len(a[0])
    value = 1

    for i in range(m):
        for j in range(n):
            a[i][j] = value
            value = value + 1

# Execute
a = [[0, 0, 0], [0, 0, 0]]
fill_matrix(a)
for element in a:
    print(element)



