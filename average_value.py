def average_value(nums):
    n = len(nums)
    average = 0
    count = 0

    for k in range(n):
        if nums[k] > 0:
            average = average + nums[k]
            count = count + 1
    if count > 0:
        average = average / count
    return average

# Function execute
numbers = [2, -1, 4, -3, 0, 1, 9, -6, 3]
print(numbers)
average = average_value(numbers)
print("Positive Average = ", average)
