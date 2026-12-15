# Python function arguments can be categorized as:
#
# | Type | Syntax | Purpose |
# |---|---|---|
# | Positional | `func(a, b)` | Passed by position |
# | Keyword | `func(a=1, b=2)` | Passed by name |
# | Default | `def func(a=10)` | Uses a value when omitted |
# | Positional-only | `def func(a, /)` | Cannot use keywords |
# | Keyword-only | `def func(*, a)` | Cannot use position |
# | Variable positional | `def func(*args)` | Accepts extra positional arguments |
# | Variable keyword | `def func(**kwargs)` | Accepts extra named arguments |
#
# ## 1. Positional Arguments
#
# Values are assigned according to their position:
#
# ```python
# def introduce(name, age):
#     print(name, age)
#
# introduce("Amit", 30)
# ```
#
# Output:
#
# ```text
# Amit 30
# ```
#
# Changing the order changes the meaning:
#
# ```python
# introduce(30, "Amit")
# # age receives "Amit", name receives 30
# ```
#
# ## 2. Keyword Arguments
#
# Values are assigned by parameter name:
#
# ```python
# def introduce(name, age):
#     print(name, age)
#
# introduce(name="Amit", age=30)
# introduce(age=30, name="Amit")
# ```
#
# Output:
#
# ```text
# Amit 30
# Amit 30
# ```
#
# Keyword arguments can be combined with positional arguments:
#
# ```python
# introduce("Amit", age=30)
# ```
#
# Positional arguments must come before keyword arguments:
#
# ```python
# introduce(name="Amit", 30)  # SyntaxError
# ```
#
# ## 3. Default Arguments
#
# A default argument is used when no value is passed:
#
# ```python
# def greet(name="Guest"):
#     print(f"Hello, {name}")
#
# greet("Amit")
# greet()
# ```
#
# Output:
#
# ```text
# Hello, Amit
# Hello, Guest
# ```
#
# Parameters with default values must appear after required parameters:
#
# ```python
# def create_user(name, role="Member"):
#     print(name, role)
#
# create_user("Amit")
# create_user("Amit", "Admin")
# ```
#
# Correct:
#
# ```python
# def example(a=10, b):  # SyntaxError
#     pass
# ```
#
# Incorrect because `b` has no default while `a` does.
#
# ## 4. Positional-Only Arguments
#
# Use `/` to prevent callers from using parameter names:
#
# ```python
# def add(a, b, /):
#     return a + b
#
# print(add(10, 20))       # 30
# print(add(a=10, b=20))   # TypeError
# ```
#
# A positional-only parameter can be combined with a normal parameter:
#
# ```python
# def display(name, /, age, city):
#     print(name, age, city)
#
# display("Amit", 30, "Mumbai")
# display("Amit", age=30, city="Mumbai")
# ```
#
# Here:
#
# - `name` is positional-only.
# - `age` and `city` can be positional or keyword arguments.
#
# ## 5. Keyword-Only Arguments
#
# Use `*` to require parameter names:
#
# ```python
# def register(name, *, age, active=True):
#     print(name, age, active)
#
# register("Amit", age=30)
# register("Amit", age=30, active=False)
# ```
#
# Calling them positionally is invalid:
#
# ```python
# register("Amit", 30)
# # TypeError: register() takes 1 positional argument but 2 were given
# ```
#
# ## 6. Variable Positional Arguments (`*args`)
#
# `*args` collects extra positional arguments into a tuple:
#
# ```python
# def add(*args):
#     print(args)
#     return sum(args)
#
# print(add(1, 2, 3))        # 6
# print(add(10, 20, 30, 40)) # 100
# print(add())               # 0
# ```
#
# Using `*args` with regular arguments:
#
# ```python
# def show_items(category, *items):
#     print(category)
#
#     for item in items:
#         print("-", item)
#
# show_items("Fruits", "Apple", "Banana", "Orange")
# ```
#
# Output:
#
# ```text
# Fruits
# - Apple
# - Banana
# - Orange
# ```
#
# The name `args` is conventional, but it can be changed:
#
# ```python
# def add(*numbers):
#     return sum(numbers)
# ```
#
# `*args` must receive positional arguments:
#
# ```python
# def example(*args):
#     print(args)
#
# example(a=10)  # TypeError
# ```
#
# ## 7. Variable Keyword Arguments (`**kwargs`)
#
# `**kwargs` collects extra named arguments into a dictionary:
#
# ```python
# def show_details(**kwargs):
#     print(kwargs)
#
# show_details(name="Amit", age=30)
# ```
#
# Output:
#
# ```text
# {'name': 'Amit', 'age': 30}
# ```
#
# Example using a loop:
#
# ```python
# def create_profile(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
#
# create_profile(name="Amit", city="Mumbai", role="Developer")
# ```
#
# The name `kwargs` is conventional:
#
# ```python
# def example(**details):
#     print(details)
# ```
#
# ## 8. Combining All Argument Types
#
# ```python
# def complete_example(
#     required,
#     normal="default",
#     /,
#     *args,
#     keyword_required,
#     keyword_optional="optional",
#     **kwargs
# ):
#     print("required:", required)
#     print("normal:", normal)
#     print("args:", args)
#     print("keyword_required:", keyword_required)
#     print("keyword_optional:", keyword_optional)
#     print("kwargs:", kwargs)
#
# complete_example(
#     "A",
#     "B",
#     "C",
#     "D",
#     keyword_required="E",
#     keyword_optional="F",
#     extra="G",
#     another=10
# )
# ```
#
# Output:
#
# ```text
# required: A
# normal: B
# args: ('C', 'D')
# keyword_required: E
# keyword_optional: F
# kwargs: {'extra': 'G', 'another': 10}
# ```
#
# The parameter order is:
#
# ```python
# def function(
#     positional_only,
#     /,
#     positional_or_keyword,
#     *args,
#     keyword_only,
#     **kwargs
# ):
#     pass
# ```
#
# With defaults:
#
# ```python
# def function(
#     required,
#     optional="Default",
#     /,
#     *args,
#     required_keyword,
#     optional_keyword="Optional",
#     **kwargs
# ):
#     pass
# ```
#
# ## 9. Passing a List Using `*`
#
# Use `*` to unpack a list or tuple into positional arguments:
#
# ```python
# def add(a, b, c):
#     return a + b + c
#
# values = [10, 20, 30]
#
# print(add(*values))  # 60
# ```
#
# ## 10. Passing a Dictionary Using `**`
#
# Use `**` to unpack a dictionary into keyword arguments:
#
# ```python
# def introduce(name, age, city):
#     print(name, age, city)
#
# details = {
#     "name": "Amit",
#     "age": 30,
#     "city": "Mumbai"
# }
#
# introduce(**details)
# ```
#
# Output:
#
# ```text
# Amit 30 Mumbai
# ```
#
# ## 11. Mixing `*args` and `**kwargs`
#
# ```python
# def show(*args, **kwargs):
#     print("Positional:", args)
#     print("Keyword:", kwargs)
#
# show(10, 20, name="Amit", active=True)
# ```
#
# Output:
#
# ```text
# Positional: (10, 20)
# Keyword: {'name': 'Amit', 'active': True}
# ```
#
# ## 12. Required Keyword Arguments
#
# ```python
# def login(*, username, password):
#     print(username, password)
#
# login(username="admin", password="1234")
# ```
#
# Missing a required keyword argument raises an error:
#
# ```python
# login(username="admin")
# # TypeError: missing required keyword-only argument: 'password'
# ```
#
# ## 13. Required Positional Arguments
#
# ```python
# def subtract(a, b):
#     return a - b
#
# subtract(10, 3)
# ```
#
# Missing an argument raises an error:
#
# ```python
# subtract(10)
# # TypeError: missing required positional argument: 'b'
# ```
#
# ## 14. Avoid Mutable Default Arguments
#
# Do not use mutable values such as lists or dictionaries as default arguments:
#
# ```python
# def add_item(item, items=[]):
#     items.append(item)
#     return items
#
# print(add_item("Apple"))
# print(add_item("Banana"))
# ```
#
# Output:
#
# ```text
# ['Apple']
# ['Apple', 'Banana']
# ```
#
# The default list is reused across calls.
#
# Use `None` instead:
#
# ```python
# def add_item(item, items=None):
#     if items is None:
#         items = []
#
#     items.append(item)
#     return items
#
# print(add_item("Apple"))
# print(add_item("Banana"))
# ```
#
# Output:
#
# ```text
# ['Apple']
# ['Banana']
# ```
#
# ## 15. Argument Name Difference
#
# The terms `arguments` and `parameters` are related:
#
# ```python
# def add(a, b):  # a and b are parameters
#     return a + b
#
# add(10, 20)      # 10 and 20 are arguments
# ```
#
# - **Parameters** are names declared in the function definition.
# - **Arguments** are values supplied when the function is called.
#
# ## Quick Summary
#
# ```python
# def example(
#     positional_only,
#     /,
#     positional_or_keyword,
#     *args,
#     keyword_only,
#     **kwargs
# ):
#     pass
# ```
#
# Example calls:
#
# ```python
# example(
#     "A",
#     "B",
#     "C",
#     "D",
#     keyword_only="E",
#     extra="F"
# )
# ```
#
# - `"A"` is positional-only.
# - `"B"` is positional-or-keyword.
# - `"C"` and `"D"` are collected by `*args`.
# - `keyword_only="E"` is keyword-only.
# - `extra="F"` is collected by `**kwargs`.
