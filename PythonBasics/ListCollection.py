# ## What is a list in Python?
#
# A **list** is an ordered, changeable collection of values. Lists can contain duplicate values and can hold different data types. Create one with square brackets `[]`.
#
# ```python
# fruits = ["apple", "banana", "orange"]
# ```
#
# ## Examples
#
# **Lists of different kinds of values:**
#
# ```python
numbers = [10, 20, 30, 40]
colors = ["red", "green", "blue"]
mixed = ["Amit", 25, True]
empty = []
# ```
#
# **Access items by index** (indexes start at `0`; negative indexes count from the end):
#
# ```python
fruits = ["apple", "banana", "orange"]

print(fruits[0])  # apple
print(fruits[-1])  # orange
# ```
#
# **Change an item:**
#
# ```python
fruits[1] = "mango"
print(fruits)  # ['apple', 'mango', 'orange']
# ```
#
# **Add items:**
#
# ```python
fruits.append("grape")  # Add to the end
fruits.insert(1, "banana")  # Add at index 1
print(fruits)
# ```
#
# **Remove items:**
#
# ```python
fruits.remove("apple")  # Remove by value
last_fruit = fruits.pop()  # Remove and return the last item
print(fruits)
# ```
#
# **Get part of a list (slicing):**
#
# ```python
# numbers = [10, 20, 30, 40, 50]
#
# print(numbers[1:4])  # [20, 30, 40]
# print(numbers[:2])   # [10, 20]
# ```
#
# **Loop through a list:**
#
# ```python
for fruit in fruits:
    print(fruit)
# ```
#
# **Get the number of items:**
#
# ```python
print(len(fruits))
del fruits[1]
print(fruits)

fruits_copy = fruits.copy()
print(fruits_copy)
# print(fruits.clear())
# Delete the first item
# ```
#
# **Create a list with a comprehension:**
#
# ```python
# squares = [number ** 2 for number in range(1, 6)]
# print(squares)  # [1, 4, 9, 16, 25]
# ```
#
# Lists are useful when you want to keep several items together and may need to add, remove, or update them.
