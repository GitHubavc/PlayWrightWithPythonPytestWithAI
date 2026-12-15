# # Python Operators
#
# ## 1. Arithmetic Operators
#
# # | Operator | Meaning | Example | Result |
# # |---|---|---|---|
# # | `+` | Addition | `10 + 3` | `13` |
# # | `-` | Subtraction | `10 - 3` | `7` |
# # | `*` | Multiplication | `10 * 3` | `30` |
# # | `/` | True division | `10 / 3` | `3.3333333333333335` |
# # | `//` | Floor division | `10 // 3` | `3` |
# # | `%` | Modulus/remainder | `10 % 3` | `1` |
# # | `**` | Exponentiation | `10 ** 3` | `1000` |
#
# # ```python
print(10 + 3)  # 13
print(10 - 3)  # 7
print(10 * 3)  # 30
print(10 / 3)  # 3.3333333333333335
print(10 // 3)  # 3
print(10 % 3)  # 1
print(2 ** 4)  # 16
# # ```
#
# # Floor division rounds down:
#
# # ```python
# print(-10 // 3)  # -4
# print(-10 % 3)   # 2
# # ```
#
# # The unary arithmetic operators are:
#
# # ```python
# x = 10
#
# print(+x)  # 10
# print(-x)  # -10
# # ```
#
# # ---
#
# ## 2. Assignment Operators
#
# # | Operator | Example | Equivalent to |
# # |---|---|---|
# # | `=` | `x = 5` | `x = 5` |
# # | `+=` | `x += 3` | `x = x + 3` |
# # | `-=` | `x -= 3` | `x = x - 3` |
# # | `*=` | `x *= 3` | `x = x * 3` |
# # | `/=` | `x /= 3` | `x = x / 3` |
# # | `//=` | `x //= 3` | `x = x // 3` |
# # | `%=` | `x %= 3` | `x = x % 3` |
# # | `**=` | `x **= 3` | `x = x ** 3` |
# # | `&=` | `x &= 3` | `x = x & 3` |
# # | `|=` | `x |= 3` | `x = x | 3` |
# # | `^=` | `x ^= 3` | `x = x ^ 3` |
# # | `>>=` | `x >>= 2` | `x = x >> 2` |
# # | `<<=` | `x <<= 2` | `x = x << 2` |
#
# # ```python
# x = 10
# x += 5
# print(x)  # 15
#
# x *= 2
# print(x)  # 30
#
# x //= 4
# print(x)  # 7
# # ```
#
# Multiple assignment:
#
# ```python
# a = b = c = 10
# print(a, b, c)  # 10 10 10
# ```
#
# Tuple unpacking:
#
# ```python
# name, age, city = "Amit", 25, "London"
# print(name)  # Amit
# print(age)   # 25
# print(city)  # London
# ```
#
# Swapping variables:
#
# ```python
# a, b = 10, 20
# a, b = b, a
# print(a, b)  # 20 10
# ```
#
# ---
#
# ## 3. Comparison Operators
#
# Comparison operators return `True` or `False`.
#
# | Operator | Meaning | Example | Result |
# |---|---|---|---|
# | `==` | Equal | `5 == 5` | `True` |
# | `!=` | Not equal | `5 != 3` | `True` |
# | `>` | Greater than | `5 > 3` | `True` |
# | `<` | Less than | `5 < 3` | `False` |
# | `>=` | Greater than or equal | `5 >= 5` | `True` |
# | `<=` | Less than or equal | `3 <= 5` | `True` |
#
# ```python
print(10 == 10)  # True
print(10 != 20)  # True
print(10 > 5)  # True
print(10 < 5)  # False
print(10 >= 10)  # True
print(10 <= 5)  # False
# ```
#
# Comparisons can be chained:
#
# ```python
# age = 25
# print(18 <= age <= 60)  # True
# ```
#
# This is equivalent to:
#
# ```python
# print(18 <= age and age <= 60)
# ```
#
# Do not confuse:
#
# ```python
# x = 5
# print(x == 5)  # Comparison
# print(x = 5)   # SyntaxError
# ```
#
# ---
#
# ## 4. Logical Operators
#
# | Operator | Meaning | Example | Result |
# |---|---|---|---|
# | `and` | True only if both operands are true | `True and False` | `False` |
# | `or` | True if at least one operand is true | `True or False` | `True` |
# | `not` | Reverses a Boolean value | `not True` | `False` |
#
# ```python
print(True and True)  # True
print(True and False)  # False
print(True or False)  # True
print(False or False)  # False
print(not True)  # False
print(not False)  # True
# ```
#
# Practical example:
#
# ```python
# age = 25
# has_license = True
#
# can_drive = age >= 18 and has_license
# print(can_drive)  # True
# ```
#
# ```python
# is_student = True
# is_senior = False
# discount = is_student or is_senior
# print(discount)  # True
# ```
#
# Python `and` and `or` return operands rather than always returning `True` or `False`:
#
# ```python
# print("Hello" and "World")  # World
# print("" or "Default")      # Default
# print(0 or 100)             # 100
# print(5 and 10)             # 10
# ```
#
# This behavior is useful for default values:
#
# ```python
# username = ""
# display_name = username or "Guest"
# print(display_name)  # Guest
# ```
#
# Short-circuit evaluation:
#
# ```python
# def check():
#     print("Function executed")
#     return True
#
# print(False and check())  # check() is not called
# print(True or check())    # check() is not called
# print(True and check())   # check() is called
# ```
#
# ---
#
# ## 5. Identity Operators
#
# Identity operators compare whether two variables refer to the same object.
#
# | Operator | Meaning |
# |---|---|
# | `is` | Same object |
# | `is not` | Different objects |
#
# ```python
# a = [1, 2, 3]
# b = [1, 2, 3]
# c = a
#
# print(a is c)      # True
# print(a is b)      # False
# print(a is not b)  # True
# print(a == b)      # True
# ```
#
# Use `is` for `None`:
#
# ```python
# value = None
#
# if value is None:
#     print("No value")
# ```
#
# Prefer `is not None`:
#
# ```python
# if value is not None:
#     print("Value exists")
# ```
#
# Do not use identity operators to compare normal values:
#
# ```python
# x = 1000
# y = 1000
# print(x is y)  # Not guaranteed to be True
# print(x == y)  # True
# ```
#
# ---
#
# ## 6. Membership Operators
#
# Membership operators test whether a value occurs in a sequence or collection.
#
# | Operator | Meaning |
# |---|---|
# | `in` | Value is present |
# | `not in` | Value is absent |
#
# ```python
# print("a" in "Python")       # True
# print("p" in "Python")       # False
# print(3 in [1, 2, 3])        # True
# print(4 not in [1, 2, 3])    # True
# ```
#
# Strings:
#
# ```python
# text = "Python Programming"
#
# print("Python" in text)      # True
# print("Java" not in text)    # True
# ```
#
# Lists:
#
# ```python
# numbers = [10, 20, 30, 40]
#
# print(20 in numbers)         # True
# print(50 not in numbers)     # True
# ```
#
# Tuples:
#
# ```python
# colors = ("red", "green", "blue")
#
# print("green" in colors)     # True
# ```
#
# Dictionaries test keys by default:
#
# ```python
# person = {
#     "name": "Amit",
#     "age": 25
# }
#
# print("name" in person)          # True
# print("Amit" in person)          # False
# print("Amit" in person.values()) # True
# ```
#
# ---
#
# ## 7. Bitwise Operators
#
# Bitwise operators manipulate the individual binary bits of integers.
#
# | Operator | Meaning | Example | Result |
# |---|---|---|---|
# | `&` | AND | `5 & 3` | `1` |
# | `|` | OR | `5 | 3` | `7` |
# | `^` | XOR | `5 ^ 3` | `6` |
# | `~` | NOT | `~5` | `-6` |
# | `<<` | Left shift | `5 << 1` | `10` |
# | `>>` | Right shift | `5 >> 1` | `2` |
#
# For `5` and `3`:
#
# ```text
# 5 = 0101
# 3 = 0011
# ```
#
# ```python
# print(5 & 3)  # 0001 = 1
# print(5 | 3)  # 0111 = 7
# print(5 ^ 3)  # 0110 = 6
# print(~5)     # -6
# print(5 << 1) # 1010 = 10
# print(5 >> 1) # 0010 = 2
# ```
#
# ### Bitwise AND
#
# ```python
# print(12 & 10)  # 8
# ```
#
# ```text
# 1100
# 1010
# ----
# 1000
# ```
#
# ### Bitwise OR
#
# ```python
# print(12 | 10)  # 14
# ```
#
# ```text
# 1100
# 1010
# ----
# 1110
# ```
#
# ### Bitwise XOR
#
# ```python
# print(12 ^ 10)  # 6
# ```
#
# ```text
# 1100
# 1010
# ----
# 0110
# ```
#
# ### Bitwise NOT
#
# ```python
# print(~0)  # -1
# print(~1)  # -2
# print(~5)  # -6
# ```
#
# Bitwise NOT follows:
#
# ```python
# ~x = -(x + 1)
# ```
#
# ### Left Shift
#
# Shifting left by `n` positions multiplies by `2 ** n`:
#
# ```python
# print(3 << 1)  # 6
# print(3 << 2)  # 12
# print(3 << 3)  # 24
# ```
#
# ### Right Shift
#
# Shifting right by `n` positions performs integer division by `2 ** n`:
#
# ```python
# print(20 >> 1)  # 10
# print(20 >> 2)  # 5
# print(20 >> 3)  # 2
# ```
#
# ---
#
# ## 8. Conditional/Ternary Operator
#
# Python's conditional expression has the form:
#
# ```python
# value_if_true if condition else value_if_false
# ```
#
# ```python
# age = 20
# status = "Adult" if age >= 18 else "Minor"
# print(status)  # Adult
# ```
#
# ```python
# a = 10
# b = 20
# maximum = a if a > b else b
# print(maximum)  # 20
# ```
#
# ```python
# number = 7
# result = "Even" if number % 2 == 0 else "Odd"
# print(result)  # Odd
# ```
#
# Multiple conditional expressions:
#
# ```python
# score = 85
#
# grade = "A" if score >= 90 else (
#     "B" if score >= 80 else (
#         "C" if score >= 70 else "F"
#     )
# )
#
# print(grade)  # B
# ```
#
# ---
#
# ## 9. Walrus Operator
#
# The walrus operator `:=` assigns a value to a variable as part of an expression.
#
# ```python
# print(text := "Hello")
# print(text)  # Hello
# ```
#
# Using it in a `while` loop:
#
# ```python
# while (number := int(input("Enter a number (0 to stop): "))):
#     print("You entered:", number)
# ```
#
# Using it in an `if` statement:
#
# ```python
# if (length := len("Python")) > 5:
#     print("The text length is", length)
# ```
#
# Using it in a list comprehension:
#
# ```python
# numbers = [1, 2, 3, 4, 5]
#
# squares = [square for number in numbers
#            if (square := number ** 2) > 10]
#
# print(squares)  # [16, 25]
# ```
#
# ---
#
# ## 10. Membership in Comprehensions
#
# The `in` operator is often used in comprehensions:
#
# ```python
# numbers = [1, 2, 3, 4, 5]
# even_numbers = [n for n in numbers if n % 2 == 0]
#
# print(even_numbers)  # [2, 4]
# ```
#
# ---
#
# ## 11. String Operators
#
# The `+` operator concatenates strings:
#
# ```python
first = "Hello"
second = "World"

print(first + " " + second)  # Hello World
print(first, second)  # Hello World
print(True, False)  # Hello World
print(True + False)  # True=1 False = 0
# ```
#
# The `*` operator repeats strings:
#
# ```python
# print("Python " * 3)  # Python Python Python
# print("-" * 20)       # --------------------
# ```
#
# The sequence operators apply to lists and tuples too:
#
# ```python
# print([1, 2] + [3, 4])  # [1, 2, 3, 4]
# print([1, 2] * 3)       # [1, 2, 1, 2, 1, 2]
# ```
#
# ---
#
# ## 12. Indexing and Slicing Operators
#
# Python uses `[]` for indexing and slicing.
#
# ```python
# text = "Python"
# print(text[0])   # P
# print(text[-1])  # n
# ```
#
# Slice syntax:
#
# ```python
# text = "Python"
#
# print(text[0:3])   # Pyt
# print(text[:3])    # Pyt
# print(text[3:])    # hon
# print(text[::2])   # Pto
# print(text[::-1])  # nohtyP
# ```
#
# List indexing:
#
# ```python
# numbers = [10, 20, 30, 40]
#
# print(numbers[0])    # 10
# print(numbers[-1])   # 40
# print(numbers[1:3])  # [20, 30]
# ```
#
# Dictionary indexing:
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# print(person["name"])  # Amit
# ```
#
# ---
#
# ## 13. Attribute and Method Operators
#
# The dot operator accesses attributes and methods:
#
# ```python
# text = "Python"
#
# print(text.upper())       # PYTHON
# print(text.capitalize())  # Python
# print(text.startswith("Py"))  # True
# ```
#
# Example with custom objects:
#
# ```python
# class Person:
#     def __init__(self, name):
#         self.name = name
#
#     def greet(self):
#         return f"Hello, my name is {self.name}"
#
# person = Person("Amit")
#
# print(person.name)   # Amit
# print(person.greet())  # Hello, my name is Amit
# ```
#
# ---
#
# ## 14. Function Call and Container Operators
#
# Parentheses call a function:
#
# ```python
# def add(a, b):
#     return a + b
#
# print(add(10, 20))  # 30
# ```
#
# Braces and brackets create containers:
#
# ```python
# numbers = [1, 2, 3]          # List
# point = (10, 20)             # Tuple
# person = {"name": "Amit"}    # Dictionary
# letters = {1, 2, 3}          # Set
# ```
#
# ---
#
# ## 15. Special Unpacking Operators
#
# ### `*args` Packing and Unpacking
#
# ```python
# def add(*numbers):
#     total = 0
#     for number in numbers:
#         total += number
#     return total
#
# print(add(10, 20, 30))  # 60
# ```
#
# Calling with an iterable:
#
# ```python
# values = [10, 20, 30]
# print(add(*values))  # 60
# ```
#
# ### `**kwargs` Packing and Unpacking
#
# ```python
# def show_details(**details):
#     print(details)
#
# show_details(name="Amit", age=25)
# # {'name': 'Amit', 'age': 25}
# ```
#
# ```python
# details = {"name": "Amit", "age": 25}
# show_details(**details)
# ```
#
# ### Unpacking in Lists
#
# ```python
# numbers = [1, 2, 3]
# combined = [0, *numbers, 4]
# print(combined)  # [0, 1, 2, 3, 4]
# ```
#
# ### Unpacking in Tuples
#
# ```python
# numbers = (1, 2, 3)
# combined = (0, *numbers, 4)
# print(combined)  # (0, 1, 2, 3, 4)
# ```
#
# ### Unpacking in Dictionaries
#
# ```python
# first = {"name": "Amit"}
# second = {"age": 25}
#
# person = {**first, **second}
# print(person)  # {'name': 'Amit', 'age': 25}
# ```
#
# ---
#
# ## 16. Matrix Multiplication Operator
#
# The `@` operator performs matrix multiplication. Built-in types do not implement it:
#
# ```python
# import numpy as np
#
# a = np.array([[1, 2], [3, 4]])
# b = np.array([[5, 6], [7, 8]])
#
# print(a @ b)
# # [[19 22]
# #  [43 50]]
# ```
#
# The assignment form is `@=`:
#
# ```python
# a = np.array([[1, 2], [3, 4]])
# a @= np.array([[5, 6], [7, 8]])
# ```
#
# ---
#
# ## 17. Operator Precedence
#
# Operations with higher precedence execute first:
#
# | Precedence | Operators |
# |---|---|
# | Highest | Parentheses: `(...)` |
# | | List, tuple, dictionary, set: `[...]`, `(...)`, `{...}` |
# | | Attribute: `object.attribute` |
# | | Indexing and slicing: `object[index]` |
# | | Function calls: `function()` |
# | | Exponentiation: `**` |
# | | Unary plus, minus, NOT: `+x`, `-x`, `~x` |
# | | Multiplication, division, floor division, modulus: `*`, `/`, `//`, `%` |
# | | Addition and subtraction: `+`, `-` |
# | | Left/right shifts: `<<`, `>>` |
# | | Bitwise AND: `&` |
# | | Bitwise XOR: `^` |
# | | Bitwise OR: `|` |
# | | Comparisons: `==`, `!=`, `>`, `<`, `>=`, `<=`, `is`, `in` |
# | | Logical NOT: `not` |
# | | Logical AND: `and` |
# | | Logical OR: `or` |
# | | Conditional expression: `if`–`else` |
# | | Assignment: `=`, `+=`, `:=` |
# | Lowest | Lambda expression |
#
# Examples:
#
# ```python
# print(2 + 3 * 4)       # 14
# print((2 + 3) * 4)     # 20
# print(2 ** 3 ** 2)     # 512
# print((2 ** 3) ** 2)   # 64
# print(10 - 3 - 2)      # 5
# print(10 / 2 * 3)      # 15.0
# ```
#
# When in doubt, use parentheses:
#
# ```python
# result = (10 + 5) * 2
# print(result)  # 30
# ```
#
# ---
#
# ## 18. Operator Overloading
#
# Classes can customize operators through special methods:
#
# ```python
# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def __add__(self, other):
#         return Vector(self.x + other.x, self.y + other.y)
#
#     def __str__(self):
#         return f"Vector({self.x}, {self.y})"
#
# v1 = Vector(2, 3)
# v2 = Vector(4, 5)
#
# print(v1 + v2)  # Vector(6, 8)
# ```
#
# Common special methods:
#
# | Operator | Special Method |
# |---|---|
# | `+` | `__add__` |
# | `-` | `__sub__` |
# | `*` | `__mul__` |
# | `/` | `__truediv__` |
# | `//` | `__floordiv__` |
# | `%` | `__mod__` |
# | `**` | `__pow__` |
# | `==` | `__eq__` |
# | `!=` | `__ne__` |
# | `<` | `__lt__` |
# | `<=` | `__le__` |
# | `>` | `__gt__` |
# | `>=` | `__ge__` |
# | `len()` | `__len__` |
# | `in` | `__contains__` |
# | `[]` | `__getitem__` |
# | `[]=` | `__setitem__` |
# | `str()` | `__str__` |
#
# ### Length Operator
#
# `len()` is not technically an operator but is commonly considered one of Python's built-in operations:
#
# ```python
# print(len("Python"))       # 6
# print(len([1, 2, 3]))      # 3
# print(len({"a": 1}))       # 1
# ```
#
# ### Deletion Operator
#
# ```python
# numbers = [10, 20, 30]
#
# del numbers[1]
# print(numbers)  # [10, 30]
# ```
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# del person["age"]
# print(person)  # {'name': 'Amit'}
# ```
#
# A variable can also be deleted:
#
# ```python
# x = 10
# del x
# # print(x) raises NameError
# ```
