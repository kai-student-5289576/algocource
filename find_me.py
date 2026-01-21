def find_me(nums, a) -> int:
    n = len(nums)
    index = -1
    k = 0

    while k <= n - 1 and index == - 1:
        if nums[k] == a:
            index = k
        else:
            k += 1

    return index

numbers = [1, 22, 36, 4, 15, 6, 47, 18, 94234]
print("Find me 1, index at:", find_me(numbers, 1))
print("Find me 15, index at:", find_me(numbers, 15))
print("Find me 16, index at:", find_me(numbers, 16))