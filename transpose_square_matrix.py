def transpose_square_matrix(nums):
    rows = len(nums)

    for i in range(1, rows):
        for j in range(i):
            value = nums[i][j]
            nums[i][j] = nums[j][i]
            nums[j][i] = value

# Function execute
numbers = [[11, 12, 13, 14], [21, 22, 23, 24], [31, 32, 33, 34], [41, 42, 43, 44]]
for number in numbers:
    print(number)

transpose_square_matrix(numbers)
print('Result:')
for number in numbers:
    print(number)