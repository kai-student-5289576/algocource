# Create binary tree
count = 1  # For nodes numbering


class MyClass:
    def __init__(self):  # Constructor
        global count
        self.name = "<" + str(count) + ">"
        count += 1
        self.next = {}


def binary_tree(n):  # Function for tree creating
    a = MyClass()  # Node creating
    if n == 0:  # Terminal node
        a.next[1] = None
        a.next[2] = None
    else:  # Usual node
        a.next[1] = binary_tree(n - 1)
        a.next[2] = binary_tree(n - 1)
    return a


def show(a):  # Display values of the tree
    print(a.name, end="")
    for k in [1, 2]:
        if a.next[k] is not None:
            show(a.next[k])


# Function execute
a = binary_tree(3)
print("Nodes of tree:")
show(a)
