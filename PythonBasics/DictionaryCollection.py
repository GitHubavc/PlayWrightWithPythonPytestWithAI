# # Dictionaries in Python
#
# A **dictionary** (`dict`) stores data as **key–value pairs**. You use a key to look up its associated value, much like looking up a word in a dictionary.
#
# ```python
# person = {
#     "name": "Amit",
#     "age": 25,
#     "city": "London"
# }
# ```
#
# Here, `"name"`, `"age"`, and `"city"` are keys; `"Amit"`, `25`, and `"London"` are their values.
#
# ## Why dictionaries are useful
#
# Dictionaries are useful when data has meaningful labels and you want to retrieve values by those labels rather than by a numeric position.
#
# For example, a list might store a person’s details by position:
#
# ```python
# person = ["Amit", 25, "London"]
# print(person[1])  # 25, but what does index 1 represent?
# ```
#
# A dictionary makes the meaning clear:
#
# ```python
# person = {"name": "Amit", "age": 25, "city": "London"}
# print(person["age"])  # 25
# ```
#
# Dictionaries are commonly used for records, settings, lookup tables, grouped data, and data received from JSON APIs.
#
# ## Representation and syntax
#
# Dictionaries use curly braces `{}` with `key: value` pairs separated by commas:
#
# ```python
# dictionary_name = {
#     key1: value1,
#     key2: value2
# }
# ```
#
# Keys must be unique and hashable—commonly strings, numbers, or tuples containing hashable values. Values can be any type and may repeat.
#
# ```python
# example = {
#     "name": "Amit",
#     "age": 25,
#     "active": True,
#     "scores": [82, 91, 87]
# }
# ```
#
# If a key is written more than once, the last value is kept:
#
# ```python
# settings = {"theme": "light", "theme": "dark"}
# print(settings)  # {'theme': 'dark'}
# ```
#
# An empty dictionary is `{}`:
#
# ```python
# empty = {}
# ```
#
# Unlike an empty set, which is created with `set()`:
#
# ```python
# empty_dict = {}
# empty_set = set()
# ```
#
# ## Reading values
#
# Use square brackets with a key:
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# print(person["name"])  # Amit
# print(person["age"])   # 25
# ```
#
# If the key might not exist, use `get()`. It returns `None` by default instead of raising `KeyError`:
#
# ```python
# print(person.get("city"))              # None
# print(person.get("city", "Not set"))   # Not set
# ```
#
# ## Adding and changing values
#
# Assign to a key to add a new pair or update an existing value:
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# person["city"] = "London"  # Add a key
# person["age"] = 26         # Update a value
#
# print(person)
# # {'name': 'Amit', 'age': 26, 'city': 'London'}
# ```
#
# Add or update several pairs with `update()`:
#
# ```python
# person.update({"job": "Developer", "city": "Paris"})
# print(person)
# ```
#
# ## Removing values
#
# ```python
# person = {"name": "Amit", "age": 25, "city": "London"}
#
# del person["city"]             # Delete by key
# age = person.pop("age")        # Remove and return its value
# last_pair = person.popitem()   # Remove and return the last inserted pair
# ```
#
# `pop()` can use a default value if the key may be missing:
#
# ```python
# city = person.pop("city", "Unknown")
# ```
#
# Remove all pairs with `clear()`:
#
# ```python
# person.clear()
# print(person)  # {}
# ```
#
# ## Checking keys and getting the size
#
# The `in` operator checks keys, not values:
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# print("name" in person)  # True
# print("Amit" in person)  # False
# ```
#
# To check values:
#
# ```python
# print("Amit" in person.values())  # True
# ```
#
# Use `len()` for the number of key–value pairs:
#
# ```python
# print(len(person))  # 2
# ```
#
# ## Looping through a dictionary
#
# By default, a loop iterates over keys:
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# for key in person:
#     print(key)
# ```
#
# Iterate over values:
#
# ```python
# for value in person.values():
#     print(value)
# ```
#
# Iterate over keys and values with `items()`:
#
# ```python
# for key, value in person.items():
#     print(key, ":", value)
# ```
#
# Dictionaries preserve insertion order in modern Python:
#
# ```python
# colors = {"first": "red", "second": "green", "third": "blue"}
#
# for key, value in colors.items():
#     print(key, value)
# ```
#
# ## Useful dictionary methods
#
# ```python
# person = {"name": "Amit", "age": 25}
#
# print(person.keys())    # View of the keys
# print(person.values())  # View of the values
# print(person.items())   # View of the key-value pairs
# ```
#
# `setdefault()` gets a value, adding the key with a default if it is missing:
#
# ```python
# settings = {"theme": "dark"}
#
# theme = settings.setdefault("theme", "light")
# language = settings.setdefault("language", "English")
#
# print(settings)
# # {'theme': 'dark', 'language': 'English'}
# ```
#
# ## Nested dictionaries
#
# A dictionary can contain another dictionary:
#
# ```python
# students = {
#     "student_1": {"name": "Ava", "grade": 90},
#     "student_2": {"name": "Ben", "grade": 85}
# }
#
# print(students["student_1"]["name"])   # Ava
# print(students["student_2"]["grade"])  # 85
# ```
#
# ## Dictionary comprehensions
#
# A comprehension creates a dictionary from an iterable:
#
# ```python
# squares = {number: number ** 2 for number in range(1, 5)}
# print(squares)
# # {1: 1, 2: 4, 3: 9, 4: 16}
# ```
#
# With a condition:
#
# ```python
# even_squares = {
#     number: number ** 2
#     for number in range(1, 7)
#     if number % 2 == 0
# }
#
# print(even_squares)
# # {2: 4, 4: 16, 6: 36}
# ```
#
# ## Practical examples
#
# ### Counting items
#
# ```python
# words = ["apple", "banana", "apple", "orange", "banana", "apple"]
# counts = {}
#
# for word in words:
#     counts[word] = counts.get(word, 0) + 1
#
# print(counts)
# # {'apple': 3, 'banana': 2, 'orange': 1}
# ```
#
# ### Looking up a price
#
# ```python
# prices = {
#     "bread": 2.50,
#     "milk": 1.80,
#     "apples": 3.20
# }
#
# item = "milk"
# print(prices[item])  # 1.8
# ```
#
# ### Storing configuration
#
# ```python
# config = {
#     "language": "en",
#     "dark_mode": True,
#     "max_retries": 3
# }
#
# if config["dark_mode"]:
#     print("Dark mode is enabled")
# ```
#
# ### Representing a simple record
#
# ```python
# employee = {
#     "id": 104,
#     "name": "Sara",
#     "department": "Engineering",
#     "active": True
# }
#
# print(f'{employee["name"]} works in {employee["department"]}.')
# ```
#
# ## Key points
#
# - A dictionary maps **keys to values**.
# - Keys are unique; values can be duplicated.
# - Dictionaries are mutable: you can add, update, and remove pairs.
# - Use `dictionary[key]` when the key is known to exist; use `get()` when it might be missing.
# - Use a list or tuple when you mainly need an ordered sequence of items; use a dictionary when you need to look up values by meaningful keys.
