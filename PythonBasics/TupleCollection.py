# # Tuples in Python
#
# A **tuple** is an ordered collection of values. Like a list, it can contain duplicates and different data types. Unlike a list, a tuple is **immutable**: you cannot add, remove, or replace its items after it has been created.
#
# Tuples are useful for values that belong together and should stay fixed, such as coordinates, dates, or function results.
#
# ## Creating tuples
#
# ```python
numbers = (10, 20, 30)
fruits_tuple = ("apple", "banana", "orange")
mixed = ("Amit", 25, True)
print(mixed)
empty = ()

# how to modify tuple (convert into list, then update/delete/add , then convert back to tuple)
print(fruits_tuple)
fruits_list = list(fruits_tuple)
fruits_list[0] = "strawberry"
fruits_list.append("grape")

fruits_tuple = tuple(fruits_list)
print(fruits_tuple)
# ```
#
# Parentheses are often optional, but commas make the tuple:
#
# ```python
coordinates = 10, 20
print(coordinates)  # (10, 20)
# ```
#
# A one-item tuple **needs a trailing comma**:
#
# ```python
# single = ("apple",)
# print(type(single))  # <class 'tuple'>
#
# not_a_tuple = ("apple")
# print(type(not_a_tuple))  # <class 'str'>
# ```
#
# ## Accessing items
#
# Tuple indexes start at `0`. Negative indexes count backward from the end.
#
# ```python
# colors = ("red", "green", "blue")
#
# print(colors[0])   # red
# print(colors[1])   # green
# print(colors[-1])  # blue
# ```
#
# ## Slicing
#
# Slicing returns a new tuple. The ending index is excluded.
#
# ```python
# numbers = (10, 20, 30, 40, 50)
#
# print(numbers[1:4])  # (20, 30, 40)
# print(numbers[:3])   # (10, 20, 30)
# print(numbers[2:])   # (30, 40, 50)
# print(numbers[::2])  # (10, 30, 50)
# print(numbers[::-1]) # (50, 40, 30, 20, 10)
# ```
#
# ## Tuples are immutable
#
# You can read items, but cannot change them directly:
#
# ```python
# colors = ("red", "green", "blue")
#
# # colors[1] = "yellow"  # TypeError
# ```
#
# To make a modified tuple, create a new one:
#
# ```python
# colors = ("red", "green", "blue")
# colors = colors[:1] + ("yellow",) + colors[2:]
#
# print(colors)  # ('red', 'yellow', 'blue')
# ```
#
# ## Duplicates and length
#
# ```python
# values = (1, 2, 2, 3)
#
# print(len(values))  # 4
# print(values.count(2))  # 2
# print(values.index(3))  # 3
# ```
#
# `index()` raises `ValueError` if the item is not present.
#
# ## Checking membership
#
# ```python
# fruits = ("apple", "banana", "orange")
#
# print("banana" in fruits)      # True
# print("grape" not in fruits)   # True
# ```
#
# ## Looping through a tuple
#
# ```python
# fruits = ("apple", "banana", "orange")
#
# for fruit in fruits:
#     print(fruit)
# ```
#
# With indexes:
#
# ```python
# for index, fruit in enumerate(fruits):
#     print(index, fruit)
# ```
#
# ## Joining and repeating tuples
#
# The `+` operator joins tuples; `*` repeats them. Both create new tuples.
#
# ```python
# first = (1, 2)
# second = (3, 4)
#
# print(first + second)  # (1, 2, 3, 4)
# print(first * 3)       # (1, 2, 1, 2, 1, 2)
# ```
#
# ## Packing and unpacking
#
# Creating a tuple by grouping values is called **packing**:
#
# ```python
# person = "Amit", 25, "London"
# ```
#
# Assigning its values to separate variables is called **unpacking**:
#
# ```python
# name, age, city = person
#
# print(name)  # Amit
# print(age)   # 25
# print(city)  # London
# ```
#
# The number of variables normally needs to match the number of tuple items:
#
# ```python
# first, second = (10, 20)
# ```
#
# Use `*` to collect remaining items:
#
# ```python
# first, *middle, last = (10, 20, 30, 40)
#
# print(first)   # 10
# print(middle)  # [20, 30]
# print(last)    # 40
# ```
#
# ## Nested tuples
#
# A tuple can contain other tuples:
#
# ```python
# points = ((2, 3), (5, 7), (8, 1))
#
# print(points[0])     # (2, 3)
# print(points[0][1])  # 3
# ```
#
# ## Converting between lists and tuples
#
# Use `tuple()` to create a tuple from an iterable:
#
# ```python
# letters = tuple(["a", "b", "c"])
# print(letters)  # ('a', 'b', 'c')
# ```
#
# Use `list()` when you need a changeable list:
#
# ```python
# values = (10, 20, 30)
# changeable_values = list(values)
#
# changeable_values.append(40)
# print(changeable_values)  # [10, 20, 30, 40]
# ```
#
# ## Returning multiple values from a function
#
# Python functions can return several values as a tuple:
#
# ```python
# def get_person():
#     return "Amit", 25
#
# person = get_person()
# print(person)  # ('Amit', 25)
#
# name, age = get_person()
# print(name, age)  # Amit 25
# ```
#
# ## Tuples as dictionary keys
#
# A tuple containing only hashable values—such as numbers and strings—can be used as a dictionary key:
#
# ```python
# locations = {
#     (10, 20): "Park",
#     (30, 40): "Library"
# }
#
# print(locations[(10, 20)])  # Park
# ```
#
# A tuple containing a list cannot be used as a dictionary key because lists are mutable:
#
# ```python
# # invalid_key = (1, [2, 3])
# # dictionary = {invalid_key: "value"}  # TypeError
# ```
#
# ## A tuple can contain a mutable object
#
# A tuple’s items cannot be reassigned, but a mutable object inside it can still change:
#
# ```python
# data = (1, [2, 3])
#
# data[1].append(4)
# print(data)  # (1, [2, 3, 4])
# ```
#
# The tuple still references the same list; it was the list’s contents that changed.
#
# ## When to use a tuple
#
# Use a tuple when you want to:
#
# - Keep related values together, such as `(latitude, longitude)`.
# - Represent a fixed record, such as `("Amit", 25)`.
# - Return multiple values from a function.
# - Use an appropriate fixed collection as a dictionary key.
#
# Use a **list** instead when you need to add, remove, or update items.
