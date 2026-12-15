# # Sets in Python
#
# A **set** is a collection of **unique** items. Sets are mutable and do not guarantee item order, so they cannot be indexed or sliced.
#
# ## Creating sets
#
# ```python
# numbers = {1, 2, 3}
# colors = {"red", "green", "blue"}
#
# print(numbers)
# ```
#
# Duplicate values are removed automatically:
#
# ```python
# values = {1, 2, 2, 3, 3}
# print(values)  # {1, 2, 3}
# ```
#
# Use `set()` to create an empty set. `{}` creates an empty dictionary.
#
# ```python
# empty_set = set()
# empty_dict = {}
#
# print(type(empty_set))   # <class 'set'>
# print(type(empty_dict))  # <class 'dict'>
# ```
#
# Create a set from another iterable:
#
# ```python
# letters = set("hello")
# print(letters)  # Unique letters; their order may vary
#
# numbers = set([1, 2, 2, 3])
# print(numbers)  # {1, 2, 3}
# ```
#
# Set items must be **hashable** (for example, numbers, strings, and tuples containing hashable items). Lists and dictionaries cannot be set items.
#
# ```python
# valid = {(1, 2), (3, 4)}
# # invalid = {[1, 2], [3, 4]}  # TypeError
# ```
#
# ## Adding and removing items
#
# ```python
# colors = {"red", "green"}
#
# colors.add("blue")
# print(colors)  # Contains red, green, and blue; order may vary
# ```
#
# Add several items from an iterable with `update()`:
#
# ```python
# colors.update(["yellow", "purple"])
# colors.update({"black", "white"})
# ```
#
# Remove an item with `remove()`. It raises `KeyError` if the item is absent.
#
# ```python
# colors.remove("red")
# ```
#
# Use `discard()` if the item may be absent. It does not raise an error.
#
# ```python
# colors.discard("orange")
# ```
#
# Remove and return an arbitrary item with `pop()`:
#
# ```python
# item = colors.pop()
# print(item)
# ```
#
# Remove all items with `clear()`:
#
# ```python
# colors.clear()
# print(colors)  # set()
# ```
#
# ## Checking membership and looping
#
# ```python
# fruits = {"apple", "banana", "orange"}
#
# print("banana" in fruits)      # True
# print("grape" not in fruits)   # True
#
# for fruit in fruits:
#     print(fruit)
# ```
#
# The order when printing or looping over a set is not guaranteed.
#
# ## Set operations
#
# Suppose these sets represent students in two classes:
#
# ```python
# class_a = {"Ava", "Ben", "Chen"}
# class_b = {"Ben", "Dina", "Chen"}
# ```
#
# ### Union: items in either set
#
# ```python
# print(class_a | class_b)
# print(class_a.union(class_b))
# # {'Ava', 'Ben', 'Chen', 'Dina'} (order may vary)
# ```
#
# ### Intersection: items in both sets
#
# ```python
# print(class_a & class_b)
# print(class_a.intersection(class_b))
# # {'Ben', 'Chen'} (order may vary)
# ```
#
# ### Difference: items in the first set but not the second
#
# ```python
# print(class_a - class_b)
# print(class_a.difference(class_b))
# # {'Ava'}
# ```
#
# ### Symmetric difference: items in either set, but not both
#
# ```python
# print(class_a ^ class_b)
# print(class_a.symmetric_difference(class_b))
# # {'Ava', 'Dina'} (order may vary)
# ```
#
# These operations create new sets. Their assignment forms update the set in place:
#
# ```python
# a = {1, 2, 3}
# b = {3, 4}
#
# a |= b  # Union update
# print(a)  # {1, 2, 3, 4}
#
# a = {1, 2, 3}
# a &= b  # Intersection update
# print(a)  # {3}
# ```
#
# Other in-place forms are `-=`, for difference, and `^=`, for symmetric difference.
#
# ## Comparing sets
#
# ```python
# a = {1, 2}
# b = {1, 2, 3}
# c = {4, 5}
#
# print(a == {2, 1})  # True: order does not matter
# print(a != b)       # True
# print(a < b)        # True: a is a proper subset of b
# print(a <= b)       # True: a is a subset of b
# print(b > a)        # True: b is a proper superset of a
# print(b >= a)       # True: b is a superset of a
# ```
#
# Check subset or superset explicitly:
#
# ```python
# print(a.issubset(b))    # True
# print(b.issuperset(a))  # True
# print(a.isdisjoint(c))  # True: they have no shared items
# ```
#
# ## Set comprehensions
#
# Create a set using a comprehension. Duplicate results are automatically removed.
#
# ```python
# squares = {number ** 2 for number in range(1, 6)}
# print(squares)  # {1, 4, 9, 16, 25}
# ```
#
# With a condition:
#
# ```python
# even_squares = {
#     number ** 2
#     for number in range(1, 6)
#     if number % 2 == 0
# }
# print(even_squares)  # {4, 16}
# ```
#
# ## `frozenset`: an immutable set
#
# A `frozenset` cannot be changed after creation. It can be used as a dictionary key or as an item in another set.
#
# ```python
# fixed = frozenset([1, 2, 2, 3])
# print(fixed)  # frozenset({1, 2, 3})
#
# # fixed.add(4)  # AttributeError
# ```
#
# **Use a set** when you need unique items, fast membership checks, or operations such as union and intersection. Use a list or tuple when item order or indexing matters.
