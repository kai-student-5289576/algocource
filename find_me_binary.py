def find_me_binary(nums, value) -> int:
    n = len(nums)
    index = -1
    a = 1
    b = n

    while b - a > 1 and index == - 1:
        k = (a+b) // 2
        print("left: ", a, ", ", "right: ", b)
        if nums[k] == value:
            index = k
        elif value > nums[k]:
            a = k
        else:
            b = k

    return index

nums = [1, 3, 5, 7, 9, 11, 11, 13, 15]

print('Value 5: index = ', find_me_binary(nums, 5))
print('Value 11: index = ', find_me_binary(nums, 11))
print('Value 17: index = ', find_me_binary(nums, 17))
