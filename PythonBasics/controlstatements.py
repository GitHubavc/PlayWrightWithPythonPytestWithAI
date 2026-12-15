# # Python Control Statements
#
# ## 1. `if` Statement
#
# ```python
age = 20

if age >= 18:
    print("Adult")
# ```
#
# ## 2. `if-else` Statement
#
# ```python
age = 15

if age >= 18:
    print("Adult")
else:
    print("Minor")
# ```
#
# ## 3. `if-elif-else` Statement
#
# ```python
score = 85
#
if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
else:
    print("Fail")
# ```
#
# ## 4. Nested `if`
#
# ```python
# age = 25
# has_license = True
#
# if age >= 18:
#     if has_license:
#         print("Allowed to drive")
#     else:
#         print("License required")
# else:
#     print("Too young to drive")
# ```
#
# ## 5. `for` Loop
#
# ```python
# fruits = ["apple", "banana", "orange"]
#
# for fruit in fruits:
#     print(fruit)
# ```
#
# Using `range()`:
#
# ```python
# for number in range(1, 6):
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
# 5
# ```
#
# ## 6. `while` Loop
#
# ```python
# count = 1
#
# while count <= 5:
#     print(count)
#     count += 1
# ```
#
# ## 7. `break`
#
# Stops the loop:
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
# ## 8. `continue`
#
# Skips the current iteration:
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
# ## 9. `pass`
#
# Does nothing and is used as a placeholder:
#
# ```python
# for number in range(5):
#     pass
# ```
#
# ```python
# def future_function():
#     pass
# ```
#
# ## 10. `else` with Loops
#
# The loop's `else` runs only if the loop completes without `break`.
#
# ```python
# for number in range(3):
#     print(number)
# else:
#     print("Loop completed")
# ```
#
# Example with `break`:
#
# ```python
# for number in range(5):
#     if number == 3:
#         break
# else:
#     print("Loop completed")
# ```
#
# No message is printed because the loop encountered `break`.
#
# ## 11. `match-case`
#
# A match statement compares a value against patterns:
#
# ```python
# day = 3
#
# match day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case _:
#         print("Invalid day")
# ```
#
# Matching strings:
#
# ```python
# command = "start"
#
# match command:
#     case "start":
#         print("Starting")
#     case "stop":
#         print("Stopping")
#     case "restart":
#         print("Restarting")
#     case _:
#         print("Unknown command")
# ```
#
# ## 12. Loop with `break`, `continue`, and `else`
#
# ```python
# numbers = [10, 20, 30, 40]
#
# for number in numbers:
#     if number == 25:
#         continue
#     if number == 30:
#         break
#     print(number)
# else:
#     print("No break occurred")
# ```
#
# Output:
#
# ```text
# 10
# 20
# ```
#
# ## 13. Nested Loops
#
# ```python
# for row in range(1, 4):
#     for column in range(1, 4):
#         print(row, column)
# ```
#
# Printing a pattern:
#
# ```python
# for row in range(1, 6):
#     print("*" * row)
# ```
#
# Output:
#
# ```text
# *
# **
# ***
# ****
# *****
# ```
#
# ## 14. Looping Through a Dictionary
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# for key, value in person.items():
#     print(key, ":", value)
# ```
#
# ## 15. Enumerated Loop
#
# ```python
# fruits = ["apple", "banana", "orange"]
#
# for index, fruit in enumerate(fruits):
#     print(index, fruit)
# ```
#
# Output:
#
# ```text
# 0 apple
# 1 banana
# 2 orange
# ```
#
# ## 16. Infinite `while` Loop
#
# ```python
# while True:
#     value = input("Enter a command: ")
#
#     if value == "exit":
#         break
#     else:
#         print("Command:", value)
# ```
#
# ## 17. Conditional Expression
#
# The ternary-style conditional expression controls which value is assigned:
#
# ```python
# age = 20
# status = "Adult" if age >= 18 else "Minor"
#
# print(status)  # Adult
# ```
