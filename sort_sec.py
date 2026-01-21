def sort_sec(nums):
    n = len(nums)

    for m in range(n - 1):
        index = m
        value = nums[m]
        for k in range(m + 1, n):
            if nums[k] < value:
                value = nums[k]
                index = k
        if index != m:
            nums[index] = nums[m]
            nums[m] = value

# Function execute
numbers = [3, 7, 1, 9, 2, 1, 5, 10, 6, 4, 8]
print(numbers)
sort_sec(numbers)
print(numbers)
