def bubble(nums):
    n = len(nums)
    m = 1
    state = True

    while m <= n and state:
        state = False
        for i in range(n - m):
            if nums[i] > nums[i + 1]:
                num = nums[i]
                nums[i] = nums[i + 1]
                nums[i + 1] = num
                state = True
        m += 1

nums = [3, 7, 1, 9, 2, 1, 5, 10, 6, 4, 8]
print(nums)
bubble(nums)
print(nums)
