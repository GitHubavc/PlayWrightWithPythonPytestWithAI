# A **function** in Python is a reusable block of code that performs a task. It may accept input values (**arguments**) and return an output.
#
# ```python
# def greet(name):
#     return f"Hello, {name}!"
#
# message = greet("Amit")
# print(message)  # Hello, Amit!
# ```
#
# ## 1. Regular Function
#
# ```python
# def add(a, b):
#     return a + b
#
# result = add(10, 20)
# print(result)  # 30
# ```
#
# **Explanation:** `def` creates the function, `a` and `b` are parameters, and `return` sends a result back.
#
# ## 2. Function Without Arguments
#
# ```python
# def say_hello():
#     print("Hello!")
#
# say_hello()
# ```
#
# ## 3. Function Without a Return Value
#
# ```python
# def show_message(message):
#     print(message)
#
# show_message("Python")
# ```
#
# Such functions implicitly return `None`.
#
# ## 4. Function With a Default Argument
#
# ```python
# def greet(name="Guest"):
#     print(f"Hello, {name}")
#
# greet("Amit")
# greet()
# ```
#
# ## 5. Positional and Keyword Arguments
#
# ```python
# def introduce(name, age):
#     print(f"{name} is {age} years old")
#
# introduce("Amit", 30)
# introduce(age=30, name="Amit")
# ```
#
# ## 6. Variable-Positional Arguments (`*args`)
#
# ```python
# def add_numbers(*numbers):
#     total = 0
#
#     for number in numbers:
#         total += number
#
#     return total
#
# print(add_numbers(1, 2, 3))  # 6
# print(add_numbers(5, 10))    # 15
# ```
#
# `*args` collects extra positional arguments into a tuple.
#
# ## 7. Variable-Keyword Arguments (`**kwargs`)
#
# ```python
# def create_profile(**details):
#     print(details)
#
# create_profile(name="Amit", age=30, city="Mumbai")
# # {'name': 'Amit', 'age': 30, 'city': 'Mumbai'}
# ```
#
# `**kwargs` collects named arguments into a dictionary.
#
# ## 8. Combining Parameters
#
# ```python
# def calculate(operation, *numbers, rounded=False, **options):
#     print(operation)
#     print(numbers)
#     print(rounded)
#     print(options)
#
# calculate("sum", 10, 20, 30, rounded=True, currency="USD")
# ```
#
# Recommended parameter order:
#
# ```text
# normal parameters, *args, keyword-only parameters, **kwargs
# ```
#
# ## 9. Keyword-Only Arguments
#
# ```python
# def create_user(name, *, age, active=True):
#     print(name, age, active)
#
# create_user("Amit", age=30)
# ```
#
# Arguments after `*` must be passed by name.
#
# ## 10. Lambda Function
#
# A lambda is a small anonymous function.
#
# ```python
# square = lambda number: number * number
#
# print(square(5))  # 25
# ```
#
# Common use:
#
# ```python
# numbers = [1, 2, 3, 4]
#
# squares = list(map(lambda number: number ** 2, numbers))
# print(squares)  # [1, 4, 9, 16]
# ```
#
# ## 11. Generator Function
#
# A generator uses `yield` to return values one at a time.
#
# ```python
def count_to_three():
    yield 1
    yield 2
    yield 3


for number in count_to_three():
    print(number)
# ```
#
# ## 12. Generator Expression
#
# ```python
# numbers = (number * 2 for number in range(5))
#
# print(list(numbers))  # [0, 2, 4, 6, 8]
# ```
#
# ## 13. Recursive Function
#
# A recursive function calls itself.
#
# ```python
# def factorial(number):
#     if number == 0:
#         return 1
#
#     return number * factorial(number - 1)
#
# print(factorial(5))  # 120
# ```
#
# ## 14. Nested Function
#
# ```python
# def outer():
#     def inner():
#         print("Inner function")
#
#     inner()
#
# outer()
# ```
#
# ## 15. Closure
#
# A closure retains variables from an enclosing function.
#
# ```python
# def create_multiplier(multiplier):
#     def multiply(number):
#         return number * multiplier
#
#     return multiply
#
# double = create_multiplier(2)
#
# print(double(5))  # 10
# print(double(8))  # 16
# ```
#
# ## 16. Function as an Argument
#
# ```python
# def apply_operation(number, operation):
#     return operation(number)
#
# def square(number):
#     return number * number
#
# print(apply_operation(5, square))  # 25
# ```
#
# ## 17. Function as a Return Value
#
# ```python
# def get_operation(operation):
#     if operation == "double":
#         return lambda number: number * 2
#     if operation == "triple":
#         return lambda number: number * 3
#
# double = get_operation("double")
# print(double(10))  # 20
# ```
#
# ## 18. Decorator
#
# A decorator modifies another function.
#
# ```python
# def my_decorator(function):
#     def wrapper():
#         print("Before function")
#         function()
#         print("After function")
#
#     return wrapper
#
# @my_decorator
# def greet():
#     print("Hello")
#
# greet()
# ```
#
# Output:
#
# ```text
# Before function
# Hello
# After function
# ```
#
# ## 19. Async Function
#
# An async function is used for asynchronous operations.
#
# ```python
# import asyncio
#
# async def say_hello():
#     await asyncio.sleep(1)
#     print("Hello")
#
# asyncio.run(say_hello())
# ```
#
# ## 20. Method
#
# A method is a function stored inside a class.
#
# ```python
# class Person:
#     def __init__(self, name):
#         self.name = name
#
#     def greet(self):
#         print(f"Hello, I am {self.name}")
#
# person = Person("Amit")
# person.greet()
# ```
#
# - `__init__` initializes the object.
# - `self` refers to the current object.
#
# ## 21. Static Method
#
# ```python
# class MathUtils:
#     @staticmethod
#     def square(number):
#         return number * number
#
# print(MathUtils.square(5))  # 25
# ```
#
# Static methods do not receive `self`.
#
# ## 22. Class Method
#
# ```python
# class Employee:
#     company = "Tech Company"
#
#     @classmethod
#     def show_company(cls):
#         print(cls.company)
#
# Employee.show_company()
# ```
#
# Class methods receive `cls`, representing the class.
#
# ## 23. Function With Type Annotations
#
# ```python
# def multiply(a: int, b: int) -> int:
#     return a * b
#
# print(multiply(4, 5))
# ```
#
# Type annotations describe expected types but do not force runtime validation.
#
# ## 24. Function Returning Multiple Values
#
# Python functions can return multiple values as a tuple.
#
# ```python
# def calculate(a, b):
#     addition = a + b
#     subtraction = a - b
#     return addition, subtraction
#
# result_add, result_subtract = calculate(10, 3)
#
# print(result_add)      # 13
# print(result_subtract) # 7
# ```
#
# ## 25. Function Returning `None` Explicitly
#
# ```python
# def no_result():
#     return None
# ```
#
# This is the same implicit behavior as a function with no `return`.
#
# ## 26. Built-In Functions
#
# Python includes many ready-to-use functions.
#
# ```python
# print(len("Python"))       # 6
# print(max([5, 10, 20]))    # 20
# print(min([5, 10, 20]))    # 5
# print(sum([1, 2, 3]))      # 6
# print(type(10))            # <class 'int'>
# print(range(5))            # range(0, 5)
# print(sorted([3, 1, 2]))   # [1, 2, 3]
# print(isinstance(10, int)) # True
# ```
#
# ## 27. Higher-Order Functions
#
# A higher-order function accepts or returns another function.
#
# ```python
# numbers = [1, 2, 3, 4]
#
# even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
# print(even_numbers)  # [2, 4]
#
# numbers_plus_one = list(map(lambda number: number + 1, numbers))
# print(numbers_plus_one)  # [2, 3, 4, 5]
# ```
#
# ## Common Python Built-In Functions
#
# | Function | Example | Purpose |
# |---|---|---|
# | `len()` | `len([1, 2])` | Counts items |
# | `type()` | `type("Hello")` | Returns an object's type |
# | `print()` | `print("Hi")` | Prints output |
# | `input()` | `input("Name: ")` | Reads user input |
# | `int()` | `int("10")` | Converts to integer |
# | `str()` | `str(10)` | Converts to string |
# | `float()` | `float("4.5")` | Converts to float |
# | `bool()` | `bool(1)` | Converts to Boolean |
# | `range()` | `range(5)` | Generates a sequence |
# | `list()` | `list("abc")` | Creates a list |
# | `tuple()` | `tuple([1, 2])` | Creates a tuple |
# | `dict()` | `dict(a=1)` | Creates a dictionary |
# | `set()` | `set([1, 1, 2])` | Creates a set |
# | `sum()` | `sum([1, 2, 3])` | Adds values |
# | `min()` | `min([3, 1, 2])` | Finds the smallest value |
# | `max()` | `max([3, 1, 2])` | Finds the largest value |
# | `sorted()` | `sorted([3, 1, 2])` | Sorts values |
# | `enumerate()` | `enumerate(["a", "b"])` | Adds indexes |
# | `zip()` | `zip([1, 2], ["a", "b"])` | Combines sequences |
# | `map()` | `map(func, values)` | Applies a function |
# | `filter()` | `filter(func, values)` | Filters values |
# | `all()` | `all([True, True])` | True if all values are true |
# | `any()` | `any([False, True])` | True if one value is true |
# | `abs()` | `abs(-10)` | Returns absolute value |
# | `round()` | `round(3.1415, 2)` | Rounds a number |
# | `isinstance()` | `isinstance(10, int)` | Checks an object's type |
# | `hasattr()` | `hasattr(obj, "name")` | Checks whether an attribute exists |
# | `open()` | `open("file.txt")` | Opens a file |
#
# ## The Function Lifecycle
#
# ```python
# # 1. Definition
# def multiply(a, b):
#     return a * b
#
# # 2. Function call
# answer = multiply(3, 4)
#
# # 3. Result
# print(answer)  # 12
# ```
#
# This general pattern applies to almost every Python function:
#
# ```text
# def function_name(parameters):
#     # function body
#     return result
# ```
