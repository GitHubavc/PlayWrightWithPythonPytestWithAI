# ## Python Module
# A **module** is a Python file containing variables, functions, and classes.
#
# Example file: `math_operations.py`
#
# ```python
# # math_operations.py
# def add(a, b):
#     return a + b
#
#
# def multiply(a, b):
#     return a * b
# ```
#
# Import and use it:
#
# ```python
# import math_operations
#
# print(math_operations.add(10, 5))       # 15
# print(math_operations.multiply(10, 5))  # 50
# ```
#
# You can also import specific members:
#
# ```python
# from math_operations import add
#
# print(add(10, 5))  # 15
# ```
#
# Or give the module a shorter name:
#
# ```python
# import math_operations as operations
#
# print(operations.add(10, 5))  # 15
# ```
#
# ## Python Package
# A **package** is a collection of related modules organized in a directory.
#
# Example:
#
# ```text
# shop/
# ├── __init__.py
# ├── products.py
# └── payments.py
# ```
#
# `__init__.py` identifies `shop` as a package.
#
# `products.py`:
#
# ```python
# def available_products():
#     return ["Laptop", "Phone", "Tablet"]
# ```
#
# `payments.py`:
#
# ```python
# def process_payment(amount):
#     return f"Payment of ${amount} processed"
# ```
#
# Import modules from the package:
#
# ```python
# from shop import products
# from shop.payments import process_payment
#
# print(products.available_products())
# print(process_payment(500))
# ```
#
# ## Module vs. Package
#
# | Module | Package |
# |---|---|
# | A single `.py` file | A directory containing modules |
# | Example: `math_operations.py` | Example: `shop/` |
# | Import using `import math_operations` | Import using `import shop.products` |
# | Organizes code into one file | Organizes related modules |
#
# ## Key Difference
# - `math_operations.py` is a **module**.
# - `shop` is a **package**.
# - `shop/products.py` is a module inside the `shop` package.
#
# Python first searches for a package/module in the locations defined by `sys.path`. Packages are useful for larger projects because they keep the code organized, reusable, and easier to maintain.
