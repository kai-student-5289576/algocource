def fill_columns(nums):
    m = len(nums)
    n = len(nums[0])
    value = 1

    for j in range(n):
        for i in range(m):
            nums[i][j] = value
            value = value + 1

# Function execute
numbers = [[0 for j in range(4)] for i in range(3)]
print(numbers)
fill_columns(numbers)
for num in numbers:
    print(num)
