def rows_swap(nums, i, j):
    m = len(nums)
    n = len(nums[0])

    for k in range(n):
        value = nums[i][k]
        nums[i][k] = nums[j][k]
        nums[j][k] = value

# Function execute
numbers = [[11, 12, 13], [21, 22, 23], [31, 32, 33], [41, 42, 43]]
print('Source matrix:')
for number in numbers:
    print(number)

rows_swap(numbers, 0, 2)
print('Result:')
for number in numbers:
    print(number)
