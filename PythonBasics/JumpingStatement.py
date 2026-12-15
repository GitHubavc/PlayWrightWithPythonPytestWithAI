# # Jumping Statements in Python
#
# Jumping statements transfer control from one point to another. The common ones are `break`, `continue`, `pass`, `return`, `yield`, and `raise`.
#
# ## 1. `break`
#
# `break` immediately stops the loop.
#
# ```python
for number in range(1, 11):
    if number == 5:
        break
    print(number)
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
# In a `while` loop:
#
# ```python
# count = 1
#
# while True:
#     print(count)
#
#     if count == 3:
#         break
#
#     count += 1
# ```
#
# ## 2. `continue`
#
# `continue` skips the remaining code in the current iteration and starts the next iteration.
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
#     if count % 2 == 0:
#         continue
#
#     print(count)
# ```
#
# Output:
#
# ```text
# 1
# 3
# 5
# ```
#
# ## 3. `pass`
#
# `pass` does nothing. It is used when syntax requires a statement but no action is needed.
#
# ```python
# for number in range(5):
#     pass
# ```
#
# Empty `if`:
#
# ```python
# number = 10
#
# if number > 5:
#     pass
# else:
#     print("Small number")
# ```
#
# Empty function:
#
# ```python
# def future_function():
#     pass
# ```
#
# Empty class:
#
# ```python
# class EmptyClass:
#     pass
# ```
#
# ## 4. `return`
#
# `return` exits a function and optionally returns a value.
#
# ```python
# def add(a, b):
#     return a + b
#
# result = add(10, 20)
# print(result)  # 30
# ```
#
# Returning immediately:
#
# ```python
# def check_age(age):
#     if age < 18:
#         return "Minor"
#     return "Adult"
#
# print(check_age(15))  # Minor
# print(check_age(25))  # Adult
# ```
#
# Returning no value:
#
# ```python
# def greet(name):
#     print("Hello", name)
#     return
#
# greet("Amit")
# ```
#
# A function without `return` implicitly returns `None`:
#
# ```python
# def show_message():
#     print("Hello")
#
# print(show_message())  # None
# ```
#
# ## 5. `yield`
#
# `yield` pauses a generator function and sends a value back. The function continues from the same point when requested again.
#
# ```python
# def count_up_to(limit):
#     number = 1
#
#     while number <= limit:
#         yield number
#         number += 1
#
#
# for value in count_up_to(5):
#     print(value)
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
# Generator with `return`:
#
# ```python
# def get_numbers():
#     yield 10
#     yield 20
#     return
#     yield 30  # Never reached
#
#
# for number in get_numbers():
#     print(number)
# ```
#
# Output:
#
# ```text
# 10
# 20
# ```
#
# ## 6. `raise`
#
# `raise` explicitly jumps to exception handling and raises an error.
#
# ```python
# age = -5
#
# if age < 0:
#     raise ValueError("Age cannot be negative")
# ```
#
# Using `try` and `except`:
#
# ```python
# try:
#     raise ValueError("Invalid value")
# except ValueError as error:
#     print(error)
# ```
#
# Output:
#
# ```text
# Invalid value
# ```
#
# Raising inside a function:
#
# ```python
# def divide(a, b):
#     if b == 0:
#         raise ZeroDivisionError("Cannot divide by zero")
#     return a / b
#
#
# try:
#     print(divide(10, 0))
# except ZeroDivisionError as error:
#     print(error)
# ```
#
# Output:
#
# ```text
# Cannot divide by zero
# ```
#
# ## 7. `break`, `continue`, and `pass` Together
#
# ```python
# for number in range(1, 11):
#     if number == 2:
#         pass
#     elif number == 5:
#         continue
#     elif number == 8:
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
# 6
# 7
# ```
