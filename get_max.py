def get_max(nums: list[int]) -> int:
    n = len(nums)
    index = 0
    value = nums[index]

    for k in range(1, n):
        if nums[k] > value:
            value = nums[k]
            index = k
    print("Maximum is", nums[index])
    print("Index is", index)
    return value

numbers = [1, 2, 3, 4, 400, 5, 6, 7, 8, 9]
print(get_max(numbers))