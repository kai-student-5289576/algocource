class MyClass:
    pass

def create_it (nums):
    a = MyClass()
    a.value = nums[0]

    if (len(nums) > 1):
        a.next = create_it(nums[1:])
    else:
        a.next = None

    return a


def show (a):
    while(a != None):
        print(a.value, end=" ")
        a = a.next

def arrange(a):
    b = None
    while (a != None):
        x = None
        y = a
        z = a
        while (z.next != None):
            if(z.next.value > y.value):
                x = z
                y = z.next

            z = z.next

        if(x != None):
            x.next = y.next
        else:
            a = y.next
        y.next = b
        b = y

    return b

a = create_it([15, 1, 7, 2, 0, 9, 3, 61])
show(a)
a = arrange(a)
print("\n")
show(a)