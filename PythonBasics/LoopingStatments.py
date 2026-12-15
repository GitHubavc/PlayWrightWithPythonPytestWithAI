# # Python Looping Statements
#

print(list(range(1, 10, 2)))
print(list(range(1, 10)))
print(list(range(1)))
print(list(range(-10, -5)))
# ## 1. `for` Loop
#

# ```python
# fruits = ["apple", "banana", "orange"]
#
# for fruit in fruits:
#     print(fruit)
# ```
#
# Output:
#
# ```text
# apple
# banana
# orange
# ```
#
# ## 2. `for` Loop with a Tuple
#
# ```python
# numbers = (10, 20, 30)
#
# for number in numbers:
#     print(number)
# ```
#
# ## 3. `for` Loop with a String
#
# ```python
# for character in "Python":
#     print(character)
# ```
#
# ## 4. `for` Loop with a Set
#
# ```python
# colors = {"red", "green", "blue"}
#
# for color in colors:
#     print(color)
# ```
#
# Set iteration order is not guaranteed.
#
# ## 5. `for` Loop with a Dictionary
#
# Iterating over keys:
#
# ```python
person = {"name": "Amit", "age": 25}

for add in person:
    print(add)
# ```
#
# Iterating over values:
#
# ```python
# for value in person.values():
#     print(value)
# ```
#
# Iterating over key-value pairs:
#
# ```python
# for key, value in person.items():
#     print(key, "=", value)
# ```
#
# ## 6. `for` Loop with `range()`
#
# ```python
# for number in range(5):
#     print(number)
# ```
#
# Output:
#
# ```text
# 0
# 1
# 2
# 3
# 4
# ```
#
# With a starting value:
#
# ```python
# for number in range(1, 6):
#     print(number)
# ```
#
# With a step:
#
# ```python
# for number in range(1, 11, 2):
#     print(number)
# ```
#
# Output:
#
# ```text
# 1
# 3
# 5
# 7
# 9
# ```
#
# Negative step:
#
# ```python
# for number in range(10, 0, -2):
#     print(number)
# ```
#
# Output:
#
# ```text
# 10
# 8
# 6
# 4
# 2
# ```
#
# ## 7. `while` Loop
#
# ```python
count = 1

while count <= 5:
    print(count)
    count += 1
# ```
#
# Output:
#
# ```text
# 1
# 2
# 3
# 4
# 5
# ```
#
# ## 8. `while` Loop with `else`
#
# ```python
# count = 1
#
# while count <= 3:
#     print(count)
#     count += 1
# else:
#     print("Loop completed")
# ```
#
# The `else` block does not run if the loop exits through `break`.
#
# ## 9. `while True` Loop
#
# ```python
# while True:
#     command = input("Enter command: ")
#
#     if command == "stop":
#         break
# ```
#
# ## 10. Nested `for` Loops
#
# ```python
# for row in range(1, 4):
#     for column in range(1, 4):
#         print(row, column)
# ```
#
# Print a square:
#
# ```python
# for row in range(3):
#     for column in range(3):
#         print("*", end=" ")
#     print()
# ```
#
# Output:
#
# ```text
# * * *
# * * *
# * * *
# ```
#
# ## 11. Nested `while` Loops
#
# ```python
# row = 1
#
# while row <= 3:
#     column = 1
#
#     while column <= 3:
#         print(row, column)
#         column += 1
#
#     row += 1
# ```
#
# ## 12. Mixed Nested Loops
#
# ```python
# for row in range(1, 4):
#     column = 1
#
#     while column <= row:
#         print("*", end=" ")
#         column += 1
#
#     print()
# ```
#
# Output:
#
# ```text
# *
# * *
# * * *
# ```
#
# ## 13. `break`
#
# Stop a loop completely:
#
# ```python
# for number in range(1, 11):
#     if number == 5:
#         break
#     print(number)
# ```
#
# Output:
#
# ```text
# 1
# 2
# 3
# 4
# ```
#
# In a nested loop, `break` exits only the innermost loop:
#
# ```python
# for row in range(3):
#     for column in range(3):
#         if column == 1:
#             break
#         print(row, column)
# ```
#
# ## 14. `continue`
#
# Skip the current iteration:
#
# ```python
# for number in range(1, 6):
#     if number == 3:
#         continue
#     print(number)
# ```
#
# Output:
#
# ```text
# 1
# 2
# 4
# 5
# ```
#
# With `while`:
#
# ```python
# count = 0
#
# while count < 5:
#     count += 1
#
#     if count == 3:
#         continue
#
#     print(count)
# ```
#
# ## 15. `pass`
#
# Use `pass` as an empty placeholder:
#
# ```python
# for number in range(5):
#     pass
# ```
#
# ```python
# while False:
#     pass
# ```
#
# ## 16. `else` with `for`
#
# ```python
# for number in range(3):
#     print(number)
# else:
#     print("Loop completed")
# ```
#
# With a loop interruption:
#
# ```python
# for number in range(5):
#     if number == 3:
#         break
# else:
#     print("Loop completed without break")
# ```
#
# No `else` message is printed because `break` exits the loop.
#
# ## 17. `enumerate()`
#
# Add an index to a loop:
#
# ```python
# fruits = ["apple", "banana", "orange"]
#
# for index, fruit in enumerate(fruits):
#     print(index, fruit)
# ```
#
# Specify a custom starting index:
#
# ```python
# for index, fruit in enumerate(fruits, start=1):
#     print(index, fruit)
# ```
#
# ## 18. `zip()`
#
# Loop through multiple sequences together:
#
# ```python
# names = ["Amit", "Sara", "John"]
# ages = [25, 30, 22]
#
# for name, age in zip(names, ages):
#     print(name, age)
# ```
#
# Different-length sequences stop at the shortest:
#
# ```python
# a = [1, 2, 3]
# b = ["A", "B"]
#
# for pair in zip(a, b):
#     print(pair)
# ```
#
# ## 19. `reversed()`
#
# Loop in reverse:
#
# ```python
# numbers = [1, 2, 3, 4, 5]
#
# for number in reversed(numbers):
#     print(number)
# ```
#
# ## 20. `sorted()`
#
# Loop through a sorted sequence:
#
# ```python
# numbers = [40, 10, 30, 20]
#
# for number in sorted(numbers):
#     print(number)
# ```
#
# Descending order:
#
# ```python
# for number in sorted(numbers, reverse=True):
#     print(number)
# ```
#
# ## 21. List Comprehension
#
# A compact form for creating lists:
#
# ```python
# numbers = [1, 2, 3, 4, 5]
# squares = [number ** 2 for number in numbers]
#
# print(squares)
# # [1, 4, 9, 16, 25]
# ```
#
# With a condition:
#
# ```python
# even_numbers = [number for number in numbers if number % 2 == 0]
# print(even_numbers)  # [2, 4]
# ```
#
# ## 22. Set Comprehension
#
# ```python
# numbers = [1, 2, 2, 3, 3, 4]
#
# unique_squares = {number ** 2 for number in numbers}
# print(unique_squares)
# ```
#
# ## 23. Dictionary Comprehension
#
# ```python
# numbers = [1, 2, 3, 4]
#
# squares = {number: number ** 2 for number in numbers}
# print(squares)
# # {1: 1, 2: 4, 3: 9, 4: 16}
# ```
#
# ## 24. Generator Expression
#
# ```python
# numbers = range(1, 6)
# squares = (number ** 2 for number in numbers)
#
# for square in squares:
#     print(square)
# ```
#
# ## 25. Looping Through a NumPy Array
#
# ```python
# import numpy as np
#
# array = np.array([10, 20, 30])
#
# for value in array:
#     print(value)
# ```
#
# Looping through a 2D array:
#
# ```python
# array_2d = np.array([[1, 2], [3, 4], [5, 6]])
#
# for row in array_2d:
#     print(row)
# ```
#
# ## 26. Looping Through a Pandas DataFrame
#
# ```python
# import pandas as pd
#
# data = {
#     "Name": ["Amit", "Sara"],
#     "Age": [25, 30]
# }
#
# df = pd.DataFrame(data)
#
# for column_name in df:
#     print(column_name)
# ```
#
# Loop over columns and data:
#
# ```python
# for column_name, series in df.items():
#     print(column_name)
#     print(series)
# ```
#
# Loop over rows:
#
# ```python
# for index, row in df.iterrows():
#     print(index, row["Name"], row["Age"])
# ```
#
# ## 27. Looping Through a File
#
# ```python
# with open("data.txt", "r") as file:
#     for line in file:
#         print(line.strip())
# ```
#
# ## 28. Reading File Lines
#
# ```python
# with open("data.txt", "r") as file:
#     lines = file.readlines()
#
# for line in lines:
#     print(line.strip())
# ```
#
# ## 29. Loop Through a Map Object
#
# ```python
# numbers = [1, 2, 3]
# squares = map(lambda number: number ** 2, numbers)
#
# for square in squares:
#     print(square)
# ```
#
# ## 30. Loop Through a Filter Object
#
# ```python
# numbers = [1, 2, 3, 4, 5]
#
# even_numbers = filter(lambda number: number % 2 == 0, numbers)
#
# for number in even_numbers:
#     print(number)
# ```
#
# ## 31. `for-else` Search Example
#
# ```python
# numbers = [10, 20, 30, 40]
#
# for number in numbers:
#     if number == 25:
#         print("Found")
#         break
# else:
#     print("Not found")
# ```
#
# Output:
#
# ```text
# Not found
# ```
#
# ## 32. `while-else` Search Example
#
# ```python
# count = 1
#
# while count <= 5:
#     if count == 6:
#         break
#     count += 1
# else:
#     print("Reached the end")
# ```
#
# ## 33. Loop Without an Explicit Collection
#
# ```python
# number = 1
#
# while number <= 5:
#     print(number)
#     number *= 2
# ```
#
# Output:
#
# ```text
# 1
# 2
# 4
# ```
#
# ## 34. Looping with `itertools`
#
# ```python
# from itertools import count, cycle, repeat
#
# for number in count(start=1, step=2):
#     print(number)
#     if number >= 9:
#         break
# ```
#
# Cycle over items:
#
# ```python
# from itertools import cycle
#
# colors = cycle(["red", "green", "blue"])
#
# for index in range(7):
#     print(next(colors))
# ```
#
# Repeat a value:
#
# ```python
# from itertools import repeat
#
# for value in repeat("Hello", 3):
#     print(value)
# ```
#
# ## 35. Looping over a Custom Iterable
#
# ```python
# class Numbers:
#     def __init__(self):
#         self.current = 0
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         if self.current >= 5:
#             raise StopIteration
#
#         self.current += 1
#         return self.current
#
#
# for number in Numbers():
#     print(number)
# ```
#
# ## 36. Looping over an Iterator
#
# ```python
# numbers = iter([10, 20, 30])
#
# while True:
#     try:
#         print(next(numbers))
#     except StopIteration:
#         break
# ```
#
# ## 37. Infinite Generator Loop
#
# ```python
# def even_numbers():
#     number = 2
#
#     while True:
#         yield number
#         number += 2
#
#
# for number in even_numbers():
#     if number > 10:
#         break
#     print(number)
# ```
#
# Output:
#
# ```text
# 2
# 4
# 6
# 8
# 10
# ```
