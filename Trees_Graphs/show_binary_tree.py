# Create tree


class MyClass:
    def __init__(self, value):  # Constructor
        self.value = value
        self.next = [None for k in range(3)]


def show_it(a, n):  # Display values of the tree
    print(a.value, end="")
    for k in range(n):
        if a.next[k] is not None:
            show_it(a.next[k], n)


def show_me(a, n):  # Other function for display values of the tree
    for k in range(n):
        if a.next[k] is not None:
            show_me(a.next[k], n)
    print(a.value, end="")


# Function execute
# A --> | B | --> D | --> H
#       |         | --> I
#       |   | --> E
#       |   | --> F --> J
#       | C --> G

v = [MyClass(s) for s in "ABCDEFGHIJ"]
v[0].next[0] = v[1]
v[0].next[1] = v[2]
v[1].next[0] = v[3]
v[1].next[1] = v[4]
v[1].next[2] = v[5]
v[2].next[0] = v[6]
v[3].next[0] = v[7]
v[3].next[1] = v[8]
v[5].next[0] = v[9]
show_it(v[0], 3)
print()
show_me(v[0], 3)
print()
