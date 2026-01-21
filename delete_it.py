def delete_it(nums, i, j):
    rows = len(nums)
    columns = len(nums[0])
    news = [[0 for j in range(columns - 1)] for i in range(rows - 1)]

    for k in range(i):
        for m in range(j):
            news[k][m] = nums[k][m]
        for m in range(j + 1, columns):
            news[k][m - 1] = nums[k][m]

    for k in range(i + 1, rows):
        for m in range(j):
            news[k - 1][m] = nums[k][m]
        for m in range(j + 1, columns):
            news[k - 1][m - 1] = nums[k][m]

    return news

# Function execute
numbers = [[11, 12, 13], [21, 22, 23], [31, 32, 33], [41, 42, 43]]
for number in numbers:
    print(number)

print("\n Result: ")
for new in delete_it(numbers, 0, 1):
    print(new)
