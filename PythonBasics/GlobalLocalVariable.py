# A **local variable** belongs to a function. It is created when the function runs and disappears after the function finishes.
#
# A **global variable** is created outside functions and can be read from anywhere in a module.
#
# ## Local Variable
# 
# ```python
# def greet():
#     message = "Hello"
#     print(message)
#
# greet()
# print(message)  # Error: message does not exist outside greet()
# ```
#
# Output:
#
# ```text
# Hello
# ```
#
# Error:
#
# ```text
# NameError: name 'message' is not defined
# ```
#
# ## Global Variable
#
# ```python
# message = "Hello"
#
# def greet():
#     print(message)
#
# greet()
# print(message)
# ```
#
# Output:
#
# ```text
# Hello
# Hello
# ```
#
# The function reads the global variable because it does not have a local variable with that name.
#
# ## Local Variable with the Same Name as a Global Variable
#
# ```python
# name = "Global Amit"
#
# def show_name():
#     name = "Local Amit"
#     print("Inside:", name)
#
# show_name()
# print("Outside:", name)
# ```
#
# Output:
#
# ```text
# Inside: Local Amit
# Outside: Global Amit
# ```
#
# This is called **shadowing**. The local variable does not change the global one.
#
# ## Read Only When the Name Is Global
#
# ```python
# number = 10
#
# def display():
#     print(number)
#
# display()
# ```
#
# ## Change a Global Variable Using `global`
#
# Normally, assignment inside a function creates a local variable:
#
# ```python
# counter = 0
#
# def increment():
#     counter = counter + 1
#     print(counter)
#
# increment()
# ```
#
# This produces an error because Python thinks `counter` is local.
#
# ```python
# counter = 0
#
# def increment():
#     global counter
#     counter = counter + 1
#     print(counter)
#
# increment()
# increment()
# print("Final:", counter)
# ```
#
# Output:
#
# ```text
# 1
# 2
# Final: 2
# ```
#
# Use `global` before changing or creating a global variable.
#
# ## Creating a Global Variable Inside a Function
#
# ```python
# def create_variable():
#     global language
#     language = "Python"
#
# create_variable()
#
# print(language)  # Python
# ```
#
# This works, but modifying globals inside functions is usually avoided.
#
# ## Reading and Modifying a Global Object
#
# Mutable global objects can often be changed without `global`:
#
# ```python
# items = []
#
# def add_item(item):
#     items.append(item)
#
# add_item("Apple")
# add_item("Banana")
#
# print(items)
# # ['Apple', 'Banana']
# ```
#
# However, **reassignment** still requires `global`:
#
# ```python
# items = []
#
# def replace_items():
#     global items
#     items = ["New item"]
#
# replace_items()
# print(items)
# ```
#
# ## Mutating a Global Object Without `global`
#
# ```python
# settings = {"theme": "light"}
#
# def change_theme():
#     settings["theme"] = "dark"
#
# change_theme()
# print(settings)
# # {'theme': 'dark'}
# ```
#
# ```python
# numbers = [1, 2, 3]
#
# def clear_numbers():
#     numbers.clear()
#
# clear_numbers()
# print(numbers)
# # []
# ```
#
# ## Local Variables Inside a Loop
#
# ```python
# def process():
#     for number in range(3):
#         current = number * 2
#         print(current)
#
# process()
# ```
#
# `current` is local even though it was created inside a loop.
#
# ## Local Parameter Variables
#
# Function parameters are local variables:
#
# ```python
# def add(a, b):
#     result = a + b
#     return result
#
# print(add(10, 20))
# print(a)  # Error: a is local to add()
# ```
#
# ## `global` with Multiple Variables
#
# ```python
# score = 0
# level = 1
#
# def update_game():
#     global score, level
#     score = 100
#     level = 5
#
# update_game()
#
# print(score)
# print(level)
# ```
#
# ## `nonlocal`
#
# `nonlocal` modifies a variable in an enclosing function, not a module-level global:
#
# ```python
# def outer():
#     count = 0
#
#     def inner():
#         nonlocal count
#         count = count + 1
#         print("Inside:", count)
#
#     inner()
#     print("Outside inner:", count)
#
# outer()
# ```
#
# Output:
#
# ```text
# Inside: 1
# Outside inner: 1
# ```
#
# Without `nonlocal`, assigning inside `inner()` would create a new local variable:
#
# ```python
# def outer():
#     count = 0
#
#     def inner():
#         count = 10
#         print("Inner:", count)
#
#     inner()
#     print("Outer:", count)
#
# outer()
# ```
#
# Output:
#
# ```text
# Inner: 10
# Outer: 0
# ```
#
# ## `global` and `nonlocal` Together
#
# ```python
# global_value = 10
#
# def outer():
#     outer_value = 20
#
#     def inner():
#         global global_value
#         nonlocal outer_value
#         global_value = 30
#         outer_value = 40
#
#     inner()
#     print("Outer:", outer_value)
#     print("Global:", global_value)
#
# outer()
# print("Global outside:", global_value)
# ```
#
# ## Python Scope Resolution: LEGB Rule
#
# Python searches names in this order:
#
# 1. **L** — Local scope
# 2. **E** — Enclosing scope
# 3. **G** — Global scope
# 4. **B** — Built-in scope
#
# ```python
# total = 100
#
# def outer():
#     total = 50
#
#     def inner():
#         total = 25
#         print(total)
#
#     inner()
#
# outer()
# ```
#
# Output:
#
# ```text
# 25
# ```
#
# ## Examples of Each Scope
#
# ```python
# name = "Global"  # Global
#
# def outer():
#     name = "Enclosing"  # Enclosing
#
#     def inner():
#         name = "Local"  # Local
#         print(name)
#
#     inner()
#
# outer()
# ```
#
# Then test the enclosing scope:
#
# ```python
# name = "Global"
#
# def outer():
#     name = "Enclosing"
#
#     def inner():
#         print(name)
#
#     inner()
#
# outer()
# # Enclosing
# ```
#
# Without the local and enclosing variables:
#
# ```python
# name = "Global"
#
# def outer():
#     def inner():
#         print(name)
#
#     inner()
#
# outer()
# # Global
# ```
#
# Built-in scope example:
#
# ```python
# print(len([1, 2, 3]))
# ```
#
# Here, `len` is found in Python's built-in scope.
#
# ## Function-Local Variable Created by Assignment
#
# ```python
# value = "global"
#
# def function():
#     value = "local"
#     print(value)
#
# function()
# print(value)
# ```
#
# Python determines scope by function code, not by the order of calls.
#
# ## Assignment Before Reading a Global Variable
#
# ```python
# counter = 10
#
# def test():
#     print(counter)
#     counter = 20
#
# test()
# ```
#
# This is an error:
#
# ```text
# UnboundLocalError: local variable 'counter' referenced before assignment
# ```
#
# Even though `counter` exists globally, the assignment makes it local throughout the whole function.
#
# Correct:
#
# ```python
# counter = 10
#
# def test():
#     global counter
#     print(counter)
#     counter = 20
#
# test()
# print(counter)  # 20
# ```
#
# ## Module Globals vs Function Globals
#
# ```python
# course = "Python"
#
# def show_course():
#     print(course)
#
# show_course()
# ```
#
# The global variable belongs to the module where it is defined.
#
# ## Inspecting Global Variables
#
# ```python
# number = 10
#
# print(globals())
# ```
#
# `globals()` returns a dictionary containing the global namespace.
#
# Accessing a global using the dictionary:
#
# ```python
# number = 10
#
# print(globals()["number"])
# globals()["number"] = 20
#
# print(number)
# ```
#
# Output:
#
# ```text
# 20
# ```
#
# Avoid this unless dynamic variable access is necessary.
#
# ## Inspecting Local Variables
#
# ```python
# def example():
#     name = "Amit"
#     age = 30
#     print(locals())
#
# example()
# ```
#
# Possible output:
#
# ```text
# {'name': 'Amit', 'age': 30}
# ```
#
# ## Class Variables Are Not Directly Global or Local
#
# ```python
# class Student:
#     school = "ABC School"
#
#     def show(self):
#         print(Student.school)
#
# student = Student()
# student.show()
# ```
#
# Inside a method, access it using `Student.school` or `self.school`.
#
# ## Loop Variables in Python
#
# Python loop variables have function or module scope, not block scope:
#
# ```python
# for number in range(3):
#     pass
#
# print(number)  # 2
# ```
#
# Inside a function:
#
# ```python
# def example():
#     for number in range(3):
#         pass
#
#     print(number)  # 2
#
# example()
# print(number)  # Error outside the function
# ```
#
# ## Variables Inside `if` and `try`
#
# They are not block-scoped:
#
# ```python
# def example():
#     if True:
#         value = "created"
#
#     print(value)
#
# example()
# ```
#
# Output:
#
# ```text
# created
# ```
#
# ```python
# def example():
#     try:
#         value = 10
#     except Exception:
#         value = 0
#
#     print(value)
#
# example()
# ```
#
# Only function scope controls whether a variable is local.
#
# ## `delete` and Global/Local Variables
#
# Deleting a local variable:
#
# ```python
# def example():
#     value = 10
#     del value
#     print(value)
#
# example()
# ```
#
# This raises `NameError`.
#
# Deleting a global variable:
#
# ```python
# value = 10
#
# def delete_value():
#     global value
#     del value
#
# delete_value()
#
# print(value)  # Error: value no longer exists
# ```
#
# ## `global` Declared at the Wrong Location
#
# Python requires `global` before using the variable, although it can be declared after no assignments:
#
# ```python
# def example():
#     global number
#     print(number)
#     number = 20
# ```
#
# This does not work:
#
# ```python
# def example():
#     print(number)
#     global number
# ```
#
# It raises a syntax error because `global` must appear before the variable is used.
#
# ## Complete Example
#
# ```python
# company = "TechCorp"
#
# def outer(team):
#     department = "Engineering"
#
#     def inner():
#         nonlocal department
#         global company
#
#         print(team)       # Local
#         print(department) # Enclosing
#         print(company)    # Global
#         print(len([1]))   # Built-in
#
#         department = "R&D"
#         company = "NewTech"
#
#     inner()
#     print(department)
#
# outer("Backend")
# print(company)
# ```
#
# Output:
#
# ```text
# Backend
# Engineering
# TechCorp
# 1
# R&D
# NewTech
# ```
#
# ## Best Practices
#
# - Prefer local variables for data used only inside a function.
# - Avoid changing global variables from multiple functions.
# - Pass values as arguments and return results instead.
# - Use `global` only when a true module-wide state is required.
# - Use `nonlocal` for variables shared by nested functions.
# - Mutable globals can be modified internally, but reassignment requires `global`.
