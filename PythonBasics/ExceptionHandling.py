# ## 1. Exception Handling
#
# Exceptions are runtime errors. Python uses `try`, `except`, `else`, and `finally`.
#
# ```python
# try:
#     number1 = int(input("Enter first number: "))
#     number2 = int(input("Enter second number: "))
#
#     result = number1 / number2
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except ValueError:
#     print("Error: Please enter valid integers.")
# else:
#     print("Result:", result)
# finally:
#     print("Calculation completed.")
# ```
#
# ### Exception Structure
#
# ```python
# try:
#     # Code that may raise an exception
#     pass
# except ExceptionType:
#     # Code that handles the exception
#     pass
# else:
#     # Runs only when no exception occurs
#     pass
# finally:
#     # Always runs
#     pass
# ```
#
# ## 2. Syntax Errors
#
# Syntax errors occur when Python cannot understand the code.
#
# ### Incorrect
#
# ```python
# age = 20
# if age >= 18
#     print("Eligible")
# ```
#
# Error:
#
# ```text
# SyntaxError: expected ':'
# ```
#
# ### Correct
#
# ```python
# age = 20
#
# if age >= 18:
#     print("Eligible")
# ```
#
# Syntax errors are detected before the program executes and must be corrected in the source code.
#
# ## 3. Logical Errors
#
# Logical errors occur when the program runs but produces incorrect results.
#
# ### Incorrect
#
# ```python
# def calculate_average(a, b):
#     return (a + b) / 1  # Logical error
# ```
#
# Result:
#
# ```python
# print(calculate_average(10, 20))  # 30 instead of 15
# ```
#
# ### Correct
#
# ```python
# def calculate_average(a, b):
#     return (a + b) / 2
# ```
#
# ```python
# print(calculate_average(10, 20))  # 15
# ```
#
# Logical errors require debugging because Python does not report them as exceptions.
#
# ## 4. File Upload
#
# In a console application, “upload” usually means reading a file and copying or sending its contents.
#
# ### Read and copy a local file
#
# ```python
# try:
#     with open("source.txt", "rb") as source_file:
#         with open("uploads/source.txt", "wb") as destination_file:
#             destination_file.write(source_file.read())
#
#     print("File uploaded successfully.")
# except FileNotFoundError:
#     print("Source file was not found.")
# except PermissionError:
#     print("You do not have permission to access this file.")
# except OSError as error:
#     print("Upload failed:", error)
# ```
#
# For large files, copy them in chunks:
#
# ```python
# try:
#     with open("source.txt", "rb") as source_file:
#         with open("uploads/source.txt", "wb") as destination_file:
#             while True:
#                 chunk = source_file.read(1024)
#
#                 if not chunk:
#                     break
#
#                 destination_file.write(chunk)
#
#     print("File uploaded successfully.")
# except OSError as error:
#     print("Upload failed:", error)
# ```
#
# ## 5. File Download
#
# For a local application, downloading means copying a file to another location.
#
# ```python
# try:
#     with open("server/files/report.txt", "rb") as source_file:
#         with open("downloads/report.txt", "wb") as destination_file:
#             while True:
#                 chunk = source_file.read(1024)
#
#                 if not chunk:
#                     break
#
#                 destination_file.write(chunk)
#
#     print("File downloaded successfully.")
# except FileNotFoundError:
#     print("The server file was not found.")
# except PermissionError:
#     print("You do not have permission to access this location.")
# except OSError as error:
#     print("Download failed:", error)
# ```
#
# ## Downloading a File from the Internet
#
# ```python
# from urllib.request import urlretrieve
# from urllib.error import URLError
#
# url = "https://example.com/report.pdf"
#
# try:
#     urlretrieve(url, "downloads/report.pdf")
#     print("File downloaded successfully.")
# except URLError as error:
#     print("Download failed:", error.reason)
# except OSError as error:
#     print("Could not save the file:", error)
# ```
#
# For websites or APIs, libraries such as `requests` are commonly used:
#
# ```python
# import requests
#
# url = "https://example.com/report.pdf"
#
# try:
#     response = requests.get(url, timeout=10)
#     response.raise_for_status()
#
#     with open("downloads/report.pdf", "wb") as file:
#         file.write(response.content)
#
#     print("File downloaded successfully.")
# except requests.exceptions.Timeout:
#     print("The download request timed out.")
# except requests.exceptions.HTTPError as error:
#     print("HTTP error:", error)
# except requests.exceptions.RequestException as error:
#     print("Download failed:", error)
# ```
#
# ## Summary
#
# - **Syntax error:** The code violates Python grammar.
# - **Logical error:** The code runs but calculates or behaves incorrectly.
# - **Runtime/exception error:** An error occurs while the program is running.
# - **Upload:** Send or copy a file to another location.
# - **Download:** Receive or copy a file from another location.
#
# `SyntaxError` is also an exception type, but syntax errors normally occur while the source code is being parsed rather than handled through `try`/`except`.
