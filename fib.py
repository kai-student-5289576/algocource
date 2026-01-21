def fib(array: list[int]):
    n = len(array)
    array[0] = 1
    array[1] = 1

    for k in range(2, n):
        array[k] = array[k - 1] + array[k - 2]

nums = [0] * 15
fib(nums)
print(nums)