# # # Python String Examples
# #
# # ## 1. Creating Strings
# #
# # ```python
# name = "Amit"
# message = 'Hello'
# text = """Multiple
# # line
# # string"""
# #
# print(name)
# print(message)
# print(text)
# # ```
# #
# # Empty string:
# #
# # ```python
# # empty = ""
# # print(empty)  #
# # ```
# #
# # ## 2. String Concatenation
# #
# # ```python
# # first_name = "Amit"
# # last_name = "Patel"
# #
# # full_name = first_name + " " + last_name
# # print(full_name)  # Amit Patel
# # ```
# #
# # Concatenation with `+=`:
# #
# # ```python
# # message = "Hello"
# # message += " World"
# # print(message)  # Hello World
# # ```
# #
# # ## 3. String Repetition
# #
# # ```python
# # print("Python " * 3)
# # # Python Python Python
# # ```
# #
# # ```python
# # print("-" * 20)
# # # --------------------
# # ```
# #
# # ## 4. String Length
# #
# # ```python
# # text = "Python"
# # print(len(text))  # 6
# # ```
# #
# # ## 5. String Indexing
# #
# # ```python
# # text = "Python"
# #
# # print(text[0])   # P
# # print(text[2])   # t
# # print(text[-1])  # n
# # print(text[-3])  # h
# # ```
# #
# # ## 6. String Slicing
# #
# # ```python
# # text = "Python"
# #
# # print(text[0:3])   # Pyt
# # print(text[:3])    # Pyt
# # print(text[3:])    # hon
# # print(text[2:5])   # tho
# # print(text[::2])   # Pto
# # print(text[::-1])  # nohtyP
# # ```
# #
# # ## 7. Iterating Through a String
# #
# # ```python
# # for character in "Python":
# #     print(character)
# # ```
# #
# # Using an index:
# #
# # ```python
# # text = "Python"
# #
# # for index in range(len(text)):
# #     print(index, text[index])
# # ```
# #
# # ## 8. Membership Operators
# #
# # ```python
# # text = "Python Programming"
# #
# # print("Python" in text)       # True
# # print("Java" not in text)     # True
# # print("x" in text)            # False
# # ```
# #
# # ## 9. String Comparison
# #
# # ```python
# # print("Python" == "Python")  # True
# # print("Python" == "python")  # False
# # print("A" < "B")             # True
# # ```
# #
# # ## 10. `upper()`
# #
# # ```python
# # text = "python"
# # print(text.upper())  # PYTHON
# # ```
# #
# # ## 11. `lower()`
# #
# # ```python
# # text = "PYTHON"
# # print(text.lower())  # python
# # ```
# #
# # ## 12. `casefold()`
# #
# # ```python
# # text = "PYTHON"
# # print(text.casefold())  # python
# # ```
# #
# # It is generally more effective than `lower()` for caseless comparisons:
# #
# # ```python
# # print("Straße".casefold())  # strasse
# # ```
# #
# # ## 13. `capitalize()`
# #
# # ```python
# # text = "python programming"
# # print(text.capitalize())
# # # Python programming
# # ```
# #
# # ## 14. `title()`
# #
# # ```python
# # text = "python programming language"
# # print(text.title())
# # # Python Programming Language
# # ```
# #
# # ## 15. `swapcase()`
# #
# # ```python
# # text = "PyThOn"
# # print(text.swapcase())  # pYtHoN
# # ```
# #
# # ## 16. `strip()`
# #
# # ```python
# # text = "   Hello World   "
# #
# # print(text.strip())   # Hello World
# # print(text.lstrip())  # Hello World
# # print(text.rstrip())  #    Hello World
# # ```
# #
# # Removing specific characters:
# #
# # ```python
# # text = "***Hello***"
# #
# # print(text.strip("*"))  # Hello
# # print(text.lstrip("*")) # Hello***
# # print(text.rstrip("*")) # ***Hello
# # ```
# #
# # ## 17. `replace()`
# #
# # ```python
# # text = "I like Java"
# #
# # print(text.replace("Java", "Python"))
# # # I like Python
# # ```
# #
# # Replacing a limited number of occurrences:
# #
# # ```python
# # text = "one one one"
# #
# # print(text.replace("one", "two", 2))
# # # two two one
# # ```
# #
# # ## 18. `split()`
# #
# # ```python
# # text = "Python Java C++"
# #
# # words = text.split()
# # print(words)
# # # ['Python', 'Java', 'C++']
# # ```
# #
# # Splitting on a comma:
# #
# # ```python
# # text = "Amit,Sara,John"
# #
# # names = text.split(",")
# # print(names)
# # # ['Amit', 'Sara', 'John']
# # ```
# #
# # Maximum number of splits:
# #
# # ```python
# # text = "Amit:Sara:John"
# #
# # print(text.split(":", 1))
# # # ['Amit', 'Sara:John']
# # ```
# #
# # ## 19. `rsplit()`
# #
# # ```python
# # text = "Amit:Sara:John"
# #
# # print(text.rsplit(":", 1))
# # # ['Amit:Sara', 'John']
# # ```
# #
# # ## 20. `splitlines()`
# #
# # ```python
# # text = "Python\nJava\nC++"
# #
# # print(text.splitlines())
# # # ['Python', 'Java', 'C++']
# # ```
# #
# # ## 21. `join()`
# #
# # ```python
# # words = ["Python", "Java", "C++"]
# #
# # text = " ".join(words)
# # print(text)
# # # Python Java C++
# # ```
# #
# # ```python
# # numbers = ["1", "2", "3"]
# # print(",".join(numbers))
# # # 1,2,3
# # ```
# #
# # ```python
# # characters = ["P", "y", "t", "h", "o", "n"]
# # print("".join(characters))
# # # Python
# # ```
# #
# # ## 22. `find()`
# #
# # ```python
# # text = "Python Programming"
# #
# # print(text.find("Python"))     # 0
# # print(text.find("Programming")) # 7
# # print(text.find("Java"))       # -1
# # ```
# #
# # Specifying a search range:
# #
# # ```python
# # text = "Python Python"
# #
# # print(text.find("Python", 1))  # 7
# # ```
# #
# # ## 23. `rfind()`
# #
# # ```python
# # text = "Python Python"
# #
# # print(text.rfind("Python"))  # 7
# # ```
# #
# # ## 24. `index()`
# #
# # ```python
# # text = "Python Programming"
# #
# # print(text.index("Programming"))  # 7
# # ```
# #
# # `index()` raises an exception if it finds nothing:
# #
# # ```python
# # try:
# #     print(text.index("Java"))
# # except ValueError:
# #     print("Text not found")
# # ```
# #
# # ## 25. `rindex()`
# #
# # ```python
# # text = "Python Python"
# #
# # print(text.rindex("Python"))  # 7
# # ```
# #
# # ## 26. `count()`
# #
# # ```python
# # text = "Python Python Python"
# #
# # print(text.count("Python"))  # 3
# # print(text.count("P"))       # 3
# # print(text.count("Java"))    # 0
# # ```
# #
# # ## 27. `startswith()`
# #
# # ```python
# # text = "Python Programming"
# #
# # print(text.startswith("Python"))  # True
# # print(text.startswith("Java"))    # False
# # ```
# #
# # Multiple prefixes:
# #
# # ```python
# # print(text.startswith(("Python", "Java")))  # True
# # ```
# #
# # ## 28. `endswith()`
# #
# # ```python
# # text = "document.txt"
# #
# # print(text.endswith(".txt"))  # True
# # print(text.endswith(".pdf"))  # False
# # ```
# #
# # Multiple suffixes:
# #
# # ```python
# # print(text.endswith((".txt", ".pdf")))  # True
# # ```
# #
# # ## 29. `isalpha()`
# #
# # ```python
# # print("Python".isalpha())  # True
# # print("Python3".isalpha()) # False
# # print("123".isalpha())     # False
# # ```
# #
# # ## 30. `isdigit()`
# #
# # ```python
# # print("123".isdigit())   # True
# # print("12.5".isdigit())  # False
# # print("Python".isdigit()) # False
# # ```
# #
# # ## 31. `isdecimal()`
# #
# # ```python
# # print("123".isdecimal())  # True
# # print("12.5".isdecimal()) # False
# # ```
# #
# # ## 32. `isnumeric()`
# #
# # ```python
# # print("123".isnumeric())  # True
# # print("½".isnumeric())    # True
# # ```
# #
# # ## 33. `isalnum()`
# #
# # ```python
# # print("Python123".isalnum())  # True
# # print("Python 123".isalnum()) # False
# # print("Python".isalnum())     # True
# # ```
# #
# # ## 34. `isspace()`
# #
# # ```python
# # print("   ".isspace())  # True
# # print("Python".isspace()) # False
# # ```
# #
# # ## 35. `islower()`
# #
# # ```python
# # print("python".islower())  # True
# # print("Python".islower())  # False
# # ```
# #
# # ## 36. `isupper()`
# #
# # ```python
# # print("PYTHON".isupper())  # True
# # print("Python".isupper())  # False
# # ```
# #
# # ## 37. `istitle()`
# #
# # ```python
# # print("Python Programming".istitle())  # True
# # print("python programming".istitle())  # False
# # ```
# #
# # ## 38. `zfill()`
# #
# # ```python
# # print("42".zfill(5))    # 00042
# # print("-42".zfill(5))   # -0042
# # print("+42".zfill(5))   # +0042
# # ```
# #
# # ## 39. `center()`
# #
# # ```python
# # print("Python".center(20, "-"))
# # # -------Python-------
# # ```
# #
# # ## 40. `ljust()`
# #
# # ```python
# # print("Python".ljust(10, "-"))
# # # Python----
# # ```
# #
# # ## 41. `rjust()`
# #
# # ```python
# # print("Python".rjust(10, "-"))
# # # ----Python
# # ```
# #
# # ## 42. `partition()`
# #
# # ```python
# # text = "name=Amit"
# #
# # print(text.partition("="))
# # # ('name', '=', 'Amit')
# # ```
# #
# # ## 43. `rpartition()`
# #
# # ```python
# # text = "a=b=c"
# #
# # print(text.rpartition("="))
# # # ('a=b', '=', 'c')
# # ```
# #
# # ## 44. `expandtabs()`
# #
# # ```python
# # text = "Name\tAge"
# #
# # print(text.expandtabs(10))
# # # Name      Age
# # ```
# #
# # ## 45. `encode()`
# #
# # ```python
# # text = "Python"
# #
# # encoded = text.encode("utf-8")
# # print(encoded)
# # # b'Python'
# # ```
# #
# # ## 46. `decode()`
# #
# # ```python
# # encoded = b"Python"
# #
# # decoded = encoded.decode("utf-8")
# # print(decoded)
# # # Python
# # ```
# #
# # ## 47. `format()`
# #
# # ```python
# # name = "Amit"
# # age = 25
# #
# # text = "My name is {} and I am {} years old".format(name, age)
# # print(text)
# # # My name is Amit and I am 25 years old
# # ```
# #
# # Using indexed placeholders:
# #
# # ```python
# # text = "{0} likes {1}".format("Amit", "Python")
# # print(text)
# # # Amit likes Python
# # ```
# #
# # Using named placeholders:
# #
# # ```python
# # text = "{name} is {age} years old".format(name="Amit", age=25)
# # print(text)
# # ```
# #
# # Formatting numbers:
# #
# # ```python
# # print("Price: {:.2f}".format(99.5))
# # # Price: 99.50
# # ```
# #
# # ## 48. F-Strings
# #
# # ```python
# # name = "Amit"
# # age = 25
# #
# # text = f"My name is {name} and I am {age} years old"
# # print(text)
# # # My name is Amit and I am 25 years old
# # ```
# #
# # Expressions inside f-strings:
# #
# # ```python
# # a = 10
# # b = 20
# #
# # print(f"Sum: {a + b}")  # Sum: 30
# # ```
# #
# # Formatted numbers:
# #
# # ```python
# # price = 99.5
# # print(f"Price: {price:.2f}")  # Price: 99.50
# # ```
# #
# # Padding:
# #
# # ```python
# # number = 42
# # print(f"{number:05}")  # 00042
# # print(f"{number:>5}")  #    42
# # ```
# #
# # Conversion flags:
# #
# # ```python
# # text = "Python"
# # print(f"{text!r}")  # 'Python'
# # print(f"{text!s}")  # Python
# # ```
# #
# # ## 49. Raw Strings
# #
# # ```python
# # path = r"C:\Users\Amit\Documents"
# #
# # print(path)
# # # C:\Users\Amit\Documents
# # ```
# #
# # ## 50. Escape Characters
# #
# # ```python
# # print("Hello\nWorld")
# # ```
# #
# # Output:
# #
# # ```text
# # Hello
# # World
# # ```
# #
# # ```python
# # print("Hello\tWorld")
# # print("He said \"Hello\"")
# # print("It\'s Python")
# # print("A backslash: \\")
# # ```
# #
# # ## 51. Multi-Line Strings
# #
# # ```python
# # text = """This is
# # a multi-line
# # string"""
# #
# # print(text)
# # ```
# #
# # Using parentheses:
# #
# # ```python
# # text = (
# #     "Python "
# #     "is "
# #     "easy"
# # )
# #
# # print(text)  # Python is easy
# # ```
# #
# # ## 52. `ord()`
# #
# # ```python
# # print(ord("A"))  # 65
# # print(ord("a"))  # 97
# # ```
# #
# # ## 53. `chr()`
# #
# # ```python
# # print(chr(65))  # A
# # print(chr(97))  # a
# # ```
# #
# # ## 54. Unicode Strings
# #
# # ```python
# # text = "नमस्ते"
# #
# # print(text)
# # print(len(text))
# # ```
# #
# # ```python
# # print("Python \u2764")
# # print("Python \N{HEAVY BLACK HEART}")
# # ```
# #
# # ## 55. Substring Extraction
# #
# # ```python
# # text = "Python"
# #
# # print(text[1:4])    # yth
# # print(text[-3:])    # hon
# # print(text[:-2])    # Pyth
# # ```
# #
# # ## 56. Removing Prefix
# #
# # ```python
# # text = "test_example.py"
# #
# # print(text.removeprefix("test_"))
# # # example.py
# # ```
# #
# # ## 57. Removing Suffix
# #
# # ```python
# # text = "example.txt"
# #
# # print(text.removesuffix(".txt"))
# # # example
# # ```
# #
# # ## 58. Combining Characters
# #
# # ```python
# # print("-".join("Python"))
# # # P-y-t-h-o-n
# # ```
# #
# # ## 59. String Reversal
# #
# # ```python
# # text = "Python"
# # print(text[::-1])  # nohtyP
# # ```
# #
# # Without slicing:
# #
# # ```python
# # text = "Python"
# # reversed_text = "".join(reversed(text))
# # print(reversed_text)  # nohtyP
# # ```
# #
# # ## 60. String Formatting with Alignment
# #
# # ```python
# # print(f"{'Name':<10}{'Age':>5}")
# # print(f"{'Amit':<10}{25:>5}")
# # ```
# #
# # Output:
# #
# # ```text
# # Name         Age
# # Amit          25
# # ```
# #
# # ## 61. String as Bytes
# #
# # ```python
# # text = "Python"
# #
# # bytes_value = text.encode("utf-8")
# # print(type(bytes_value))  # <class 'bytes'>
# # print(bytes_value)       # b'Python'
# # ```
# #
# # ## 62. Creating a String from a Sequence
# #
# # ```python
# # characters = ["P", "y", "t", "h", "o", "n"]
# #
# # text = "".join(characters)
# # print(text)  # Python
# # ```
# #
# # ## 63. Checking for a Prefix or Suffix
# #
# # ```python
# # filename = "report.pdf"
# #
# # print(filename.startswith("report"))  # True
# # print(filename.endswith(".pdf"))      # True
# # ```
# #
# # ## 64. Searching for a Character
# #
# # ```python
# # text = "Python"
# #
# # print(text.find("h"))    # 3
# # print(text.rfind("n"))   # 5
# # print("z" in text)       # False
# # ```
# #
# # ## 65. Converting to a String
# #
# # ```python
# # number = 100
# # decimal = 10.5
# # result = True
# #
# # print(str(number))   # 100
# # print(str(decimal))  # 10.5
# # print(str(result))   # True
# # ```
# #
# # ## 66. Converting a String to a Number
# #
# # ```python
# # number = int("100")
# # decimal = float("10.5")
# #
# # print(number)   # 100
# # print(decimal)  # 10.5
# # ```
# #
# # ## 67. Handling JSON Strings
# #
# # ```python
# # import json
# #
# # person_json = '{"name": "Amit", "age": 25}'
# #
# # person = json.loads(person_json)
# # print(person["name"])  # Amit
# # print(person["age"])   # 25
# #
# # text = json.dumps(person)
# # print(text)
# # # {"name": "Amit", "age": 25}
# # ```
# #
# # ## 68. Regular Expressions
# #
# # ```python
# # import re
# #
# # text = "My phone number is 12345"
# #
# # match = re.search(r"\d+", text)
# #
# # if match:
# #     print(match.group())  # 12345
# # ```
# #
# # Replacing text:
# #
# # ```python
# # text = "My number is 123"
# # result = re.sub(r"\d+", "XXX", text)
# #
# # print(result)
# # # My number is XXX
# # ```
# #
# # ## 69. Palindrome Check
# #
# # ```python
# # text = "level"
# #
# # if text == text[::-1]:
# #     print("Palindrome")
# # else:
# #     print("Not palindrome")
# # ```
# #
# # ## 70. First and Last Character
# #
# # ```python
# # text = "Python"
# #
# # print(text[0])   # P
# # print(text[-1])  # n
# # ```
# #
# # ## 71. String Repetition and Length
# #
# # ```python
# # text = "Hi"
# # print((text * 4).count("H"))  # 4
# # ```
# #
# # ## 72. Password Validation Example
# #
# # ```python
# # password = "Python123"
# #
# # print(password.isalnum())  # True
# # print(len(password) >= 8)  # True
# # ```
# #
# # ## 73. Capitalized Name
# #
# # ```python
# # name = "amit"
# # print(name.capitalize())  # Amit
# # ```
# #
# # ## 74. Combining Lists into a Sentence
# #
# # ```python
# # words = ["Python", "is", "easy"]
# #
# # sentence = " ".join(words)
# # print(sentence)  # Python is easy
# # ```
# #
# # ## 75. Checking a Valid Identifier
# #
# # ```python
# # print("python".isidentifier())  # True
# # print("123python".isidentifier()) # False
# # print("python_name".isidentifier()) # True
# # ```
#
#
# # Reverse a String
#
#
# input_string = input("Enter a string buddy: ")
# rev_s=""
# for i in input_string:
#     rev_s=i+rev_s
# print("Reversed string is : ",rev_s)

# s= "Teleprompter"
# print(s[::-1])

#
# text = input("Enter a string: ")
# reversed_text = text[::-1]
# print("Reversed string:", reversed_text)
