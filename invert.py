def invert(nums: list[int]) -> None:
    n = len(nums)
    for i in range(n // 2):
        a = nums[i]
        nums[i] = nums[n - i - 1]
        nums[n - i - 1] = a


x = [1, 2, 3, 4, 5, 6, 7, 8, 9]
y = [14, 15, 16, 17, 18, 19]


print(x)
print(y)
invert(y)
print(x)
print(y)
