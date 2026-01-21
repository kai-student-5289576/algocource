def transpose_it(nums):
    rows = len(nums)
    columns = len(nums[0])
    news = [[0 for j in range(rows)] for i in range(columns)]
    for i in range(rows):
        for j in range(columns):
            news[j][i] = nums[i][j]
    return news

# Function execute
numbers = [[11, 12, 13], [21, 22, 23], [31, 32, 33], [41, 42, 43]]
for number in numbers:
    print(number)

print('Result:')
for new in transpose_it(numbers):
    print(new)
