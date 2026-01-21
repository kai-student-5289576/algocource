"""
Python Lists - Comprehensive Demonstration
This file contains examples of list operations, methods, and behaviors
"""

# ==================== Part 1: List Identity and References ====================
print("=== Part 1: List Identity and References ===\n")

# Demonstrating object identity
print("id([1, 2, 3, 4, 5]):", id([1, 2, 3, 4, 5]))

a = [1, 2, 3, 4, 5]
print("a =", a)
print("id(a):", id(a))

# Assignment creates a reference, not a copy
b = a
print("b = a")
print("id(b):", id(b))

# Modifying a affects b (they reference the same object)
a.append(6)
print("\nAfter a.append(6):")
print("id(a):", id(a))
print("id(b):", id(b))
print("a, b:", a, b)

# Both lists are modified
b.append(7)
print("\nAfter b.append(7):")
print("a, b:", a, b)

# extend() adds all elements from another list
a.extend(b)
print("\nAfter a.extend(b):")
print("a, b:", a, b)

# insert() adds element at specific position
a.insert(7, 8)
print("\nAfter a.insert(7, 8):")
print("a, b:", a, b)

# remove() removes first occurrence of value
b.remove(7)
print("\nAfter b.remove(7):")
print("a:", a)

# pop() removes and returns last element
popped = b.pop()
print("\nAfter b.pop():")
print("Popped value:", popped)
print("b:", b)


# ==================== Part 2: List Methods ====================
print("\n\n=== Part 2: List Methods ===\n")

# index() returns position of first occurrence
print("a.index(6):", a.index(6))

# count() returns number of occurrences
print("a.count(6):", a.count(6))

# reverse() reverses the list in place
a.reverse()
print("\nAfter a.reverse():")
print("a:", a)

# sort() method vs sort attribute
print("\nprint(a.sort):", a.sort)
print("This shows the method object, not the result")

# sort() returns None but sorts in place
result = a.sort()
print("\nprint(a.sort()):", result)
print("a after sorting:", a)

# clear() removes all elements
a.clear()
print("\nAfter a.clear():")
print("b:", b)


# ==================== Part 3: Working with Different Data Types ====================
print("\n\n=== Part 3: Working with Different Data Types ===\n")

# Lists can contain strings
# a.append('Zero')
print("After a.append('Zero'):")
print("a:", a)

# Lists can contain range objects
# a.append(range(12))
print("\nAfter a.append(range(12)):")
print("a:", a)

# pop() removes the last element
popped_range = a.pop()
print("\nAfter a.pop():")
print("Popped value:", popped_range)

# Using a loop to append values
for i in range(12):
    a.append(i)

print("\nAfter loop - a:", a)


# ==================== Part 4: Creating and Accessing Lists ====================
print("\n\n=== Part 4: Creating and Accessing Lists ===\n")

# Creating and accessing a list
fruits = ["apple", "banana", "orange", "mango"]
print("fruits =", fruits)
print("fruits[0] =", fruits[0], "# Output: apple")


# ==================== Part 5: List Slicing ====================
print("\n\n=== Part 5: List Slicing ===\n")

colors = ["red", "blue", "green", "yellow", "Orange"]
print("colors =", colors)

# Slicing - getting a subset
subset = colors[1:4]
print("subset = colors[1:4]")
print("subset:", subset)


# ==================== Part 6: List Comprehension ====================
print("\n\n=== Part 6: List Comprehension ===\n")

numbers = [1, 2, 3, 4]
print("numbers =", numbers)

# List comprehension to square numbers
squared_numbers = [x * x for x in numbers]
print("squared_numbers = [x * x for x in numbers]")
print("squared_numbers:", squared_numbers)


# ==================== Part 7: Nested Lists ====================
print("\n\n=== Part 7: Nested Lists ===\n")

# Creating a nested list
a = [[]]
print("a = [[]]")
print("a:", a)

# Assigning a list to first element
a[0] = [1, 2, 3, 4]
print("\nAfter a[0] = [1, 2, 3, 4]:")
print("a:", a)

# Appending a nested list
a.append([0, 0, 0, 0])
print("\nAfter a.append([0, 0, 0, 0]):")
print("a:", a)

# Accessing and modifying nested list elements
for i in range(3):
    a[1][i] = a[0][i] ** 2

print("\nAfter loop (a[1][i] = a[0][i]**2 for i in range(3)):")
print("a:", a)

# Continuing the loop for remaining element
for i in range(4):
    a[1][i] = a[0][i] ** 2

print("\nAfter complete loop (range(4)):")
print("a:", a)

print("\n=== End of Demonstration ===")
