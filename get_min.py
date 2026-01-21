def get_min(nums: list[int]) -> int:
    n = len(nums)
    index = 0
    value = nums[0]

    for k in range(1, n):
        if nums[k] < value:
            value = nums[k]
            index = k

    print("Minimal is", nums[index])
    print("Index is", index)
    return value

numbers = [100, 6,  2, 9, 1, 10, 7, 3, 10]
print(get_min(numbers))