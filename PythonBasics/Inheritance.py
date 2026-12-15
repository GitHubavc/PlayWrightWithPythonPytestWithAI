# # Sure—here’s a Python-ready version with the **examples left as executable code** and the explanations/headings written as comments.
#
# # ```python
# # INHERITANCE: A child class reuses or specializes a parent class.
#
# # Inheritance in Python
#
# **Inheritance** lets a new class reuse or specialize behavior from an existing class.
#
# - The existing class is the **parent**, **base**, or **superclass**.
# - The new class is the **child**, **derived**, or **subclass**.
#
# Use it when the child truly **is a kind of** parent. For example, an `AdminUser` is a kind of `User`. If one object merely *uses* another—such as an API client using a logger—**composition** is usually a better fit.
#
# ## Basic syntax
#
# ```python
# class Parent:
#     def greet(self):
#         return "Hello"
#
#
# class Child(Parent):
#     pass
#
#
# item = Child()
# print(item.greet())  # Hello
# ```
#
# `Child` inherits `greet()` from `Parent`.
#
# ## 1. Adding child-specific behavior
#
# A child can inherit existing methods and add its own:
#
# ```python
# class User:
#     def __init__(self, name):
#         self.name = name
#
#     def describe(self):
#         return f"User: {self.name}"
#
#
# class AdminUser(User):
#     def delete_user(self, username):
#         return f"Deleted {username}"
#
#
# admin = AdminUser("Amit")
# print(admin.describe())           # User: Amit
# print(admin.delete_user("Sam"))   # Deleted Sam
# ```
#
# ## 2. Initializing a parent with `super()`
#
# If the child defines `__init__`, Python does **not** automatically call the parent's `__init__`. Use `super()` to initialize the parent part:
#
# ```python
# class User:
#     def __init__(self, name):
#         self.name = name
#
#
# class AdminUser(User):
#     def __init__(self, name, admin_level):
#         super().__init__(name)
#         self.admin_level = admin_level
#
#
# admin = AdminUser("Amit", 2)
# print(admin.name)          # Amit
# print(admin.admin_level)   # 2
# ```
#
# Without `super().__init__(name)`, `self.name` would not be set.
#
# ## 3. Overriding a method
#
# A child can provide its own version of a parent method. This is called **method overriding**:
#
# ```python
# class Notification:
#     def send(self, message):
#         return f"Sending: {message}"
#
#
# class EmailNotification(Notification):
#     def send(self, message):
#         return f"Sending email: {message}"
#
#
# notice = EmailNotification()
# print(notice.send("Your order shipped"))
# # Sending email: Your order shipped
# ```
#
# The child implementation is used when calling `send()` on an `EmailNotification`.
#
# To extend the parent's behavior rather than replace it, call `super()`:
#
# ```python
# class LoggingNotification(Notification):
#     def send(self, message):
#         result = super().send(message)
#         return f"[LOGGED] {result}"
# ```
#
# ## 4. Inheriting class attributes and methods
#
# Children can use parent class attributes and class methods too:
#
# ```python
# class APIResource:
#     base_path = "/api"
#
#     @classmethod
#     def full_path(cls, path):
#         return f"{cls.base_path}{path}"
#
#
# class UsersResource(APIResource):
#     base_path = "/users"
#
#
# print(UsersResource.full_path("/123"))  # /users/123
# ```
#
# Because `cls` refers to the class used for the call, the subclass's `base_path` is used.
#
# ## Common inheritance patterns
#
# ### Single inheritance
#
# One child inherits from one parent:
#
# ```python
# class Animal:
#     def breathe(self):
#         return "Breathing"
#
#
# class Dog(Animal):
#     def bark(self):
#         return "Woof"
# ```
#
# ### Multilevel inheritance
#
# A class inherits from a child class, forming a chain:
#
# ```python
# class Animal:
#     def breathe(self):
#         return "Breathing"
#
#
# class Mammal(Animal):
#     def feed_milk(self):
#         return "Feeding milk"
#
#
# class Dog(Mammal):
#     def bark(self):
#         return "Woof"
#
#
# dog = Dog()
# print(dog.breathe())
# print(dog.feed_milk())
# print(dog.bark())
# ```
#
# ### Hierarchical inheritance
#
# Multiple children inherit from the same parent:
#
# ```python
# class Payment:
#     def validate(self):
#         return "Payment is valid"
#
#
# class CardPayment(Payment):
#     def pay(self):
#         return "Paid by card"
#
#
# class BankPayment(Payment):
#     def pay(self):
#         return "Paid by bank transfer"
# ```
#
# ### Multiple inheritance
#
# A child inherits from more than one parent:
#
# ```python
# class JSONFormatter:
#     def format(self, data):
#         return {"format": "json", "data": data}
#
#
# class Logger:
#     def log(self, message):
#         print(f"LOG: {message}")
#
#
# class APIHelper(JSONFormatter, Logger):
#     pass
#
#
# helper = APIHelper()
# print(helper.format({"ok": True}))
# helper.log("Request completed")
# ```
#
# Multiple inheritance can be useful for small, independent capabilities, but complex parent relationships can make behavior hard to follow.
#
# ### Hybrid inheritance
#
# Hybrid inheritance combines patterns, often including multiple inheritance. Python supports it, but it can become difficult to reason about. Prefer a simple hierarchy or composition unless there is a clear need.
#
# ## Method Resolution Order (MRO)
#
# With multiple inheritance, Python needs a rule for deciding which parent method to use. It follows the class’s **MRO** (method resolution order):
#
# ```python
# class A:
#     def identify(self):
#         return "A"
#
#
# class B(A):
#     def identify(self):
#         return "B"
#
#
# class C(A):
#     def identify(self):
#         return "C"
#
#
# class D(B, C):
#     pass
#
#
# print(D().identify())  # B
# print(D.mro())
# ```
#
# Python searches `D`, then `B`, then `C`, then `A` in this example. You can inspect the order with `ClassName.mro()`.
#
# ### Cooperative `super()` with multiple inheritance
#
# In multiple inheritance, use `super()` consistently so each class in the MRO can participate:
#
# ```python
# class Root:
#     def __init__(self, **kwargs):
#         super().__init__(**kwargs)
#
#
# class HasName(Root):
#     def __init__(self, *, name, **kwargs):
#         self.name = name
#         super().__init__(**kwargs)
#
#
# class HasRole(Root):
#     def __init__(self, *, role, **kwargs):
#         self.role = role
#         super().__init__(**kwargs)
#
#
# class User(HasName, HasRole):
#     def __init__(self, *, name, role):
#         super().__init__(name=name, role=role)
#
#
# user = User(name="Amit", role="admin")
# print(user.name, user.role)
# ```
#
# This pattern requires compatible method signatures and a clear MRO. Do not mix unrelated direct parent calls and `super()` casually.
#
# ## Abstract base classes
#
# An abstract base class defines methods that subclasses are required to implement. It is useful when several implementations should follow the same contract:
#
# ```python
# from abc import ABC, abstractmethod
#
#
# class APIClient(ABC):
#     @abstractmethod
#     def get(self, path):
#         pass
#
#
# class RequestsAPIClient(APIClient):
#     def get(self, path):
#         return f"GET {path}"
#
#
# client = RequestsAPIClient()
# print(client.get("/users"))
# ```
#
# You cannot instantiate `APIClient` until its abstract methods are implemented:
#
# ```python
# APIClient()  # TypeError
# ```
#
# ## Practical example: API testing framework
#
# A shared API client can hold common HTTP behavior, while resource-specific clients provide endpoint methods:
#
# ```python
# import requests
#
#
# class BaseAPIClient:
#     def __init__(self, base_url, token=None):
#         self.base_url = base_url.rstrip("/")
#         self.session = requests.Session()
#
#         if token:
#             self.session.headers["Authorization"] = f"Bearer {token}"
#
#     def request(self, method, path, **kwargs):
#         url = f"{self.base_url}{path}"
#         return self.session.request(
#             method,
#             url,
#             timeout=30,
#             **kwargs
#         )
#
#
# class UsersAPI(BaseAPIClient):
#     def create_user(self, payload):
#         return self.request("POST", "/users", json=payload)
#
#     def get_user(self, user_id):
#         return self.request("GET", f"/users/{user_id}")
#
#
# class OrdersAPI(BaseAPIClient):
#     def create_order(self, payload):
#         return self.request("POST", "/orders", json=payload)
#
#     def get_order(self, order_id):
#         return self.request("GET", f"/orders/{order_id}")
# ```
#
# Example use in a Behave step:
#
# ```python
# from clients.users_api import UsersAPI
#
#
# @given("the user API client is configured")
# def configure_users_api(context):
#     context.users_api = UsersAPI(
#         base_url=context.config.userdata["base_url"],
#         token=context.config.userdata.get("token")
#     )
#
#
# @when("I request user {user_id}")
# def request_user(context, user_id):
#     context.response = context.users_api.get_user(user_id)
#
#
# @then("the response status should be {status:d}")
# def check_status(context, status):
#     assert context.response.status_code == status
# ```
#
# The parent class centralizes shared request setup. The child class describes user-specific endpoints. Keep step definitions focused on connecting Gherkin steps to framework objects.
#
# ### When inheritance is not the best choice
#
# If you want to share a helper that is not meaningfully a parent type, inject it instead:
#
# ```python
# class APIClient:
#     def __init__(self, session):
#         self.session = session
#
#
# class UsersAPI:
#     def __init__(self, client):
#         self.client = client
#
#     def get_user(self, user_id):
#         return self.client.request("GET", f"/users/{user_id}")
# ```
#
# `UsersAPI` **uses** an `APIClient`; it is not itself an API client. That is composition.
#
# ## Rules and common mistakes
#
# 1. **A child class is still an instance of its parent.**
#
#    ```python
#    print(isinstance(AdminUser("Amit", 1), User))  # True
#    print(issubclass(AdminUser, User))              # True
#    ```
#
# 2. **A child `__init__` does not automatically call the parent `__init__`.** Call `super().__init__(...)` when parent initialization is needed.
#
# 3. **Overriding replaces the parent method for that child.** Call `super().method()` if you need the parent behavior too.
#
# 4. **Avoid deep, complicated hierarchies.** They make behavior and debugging harder. Prefer composition when the relationship is “has-a” or “uses-a.”
#
# 5. **Do not inherit just to copy a few methods.** A child should satisfy the parent’s meaning and expected behavior.
#
# 6. **Be careful with multiple inheritance.** Understand the MRO and use cooperative `super()` consistently.
#
# 7. **Overridden methods should keep compatible behavior.** Code that expects the parent type should still work with the child.
#
# 8. **Python’s double underscore is not strict privacy.** `__value` is name-mangled; it is not a security mechanism. A single underscore (`_value`) is the usual convention for internal attributes.
#
# 9. **Python does not select methods by argument count like some languages.** Define one method with defaults or `*args` instead of trying to overload it:
#
#    ```python
#    class Greeter:
#        def greet(self, name="there"):
#            return f"Hello, {name}"
#    ```
#
# 10. **Avoid mutable class attributes for per-object state.** They are shared by instances:
#
#     ```python
#     class Bad:
#         items = []  # Shared by every Bad instance
#     ```
#
#     Initialize per-instance data in `__init__` instead:
#
#     ```python
#     class Good:
#         def __init__(self):
#             self.items = []
#     ```
#
# ## Quick reference
#
# ```python
# class Parent:
#     def __init__(self, value):
#         self.value = value
#
#     def show(self):
#         return self.value
#
#
# class Child(Parent):
#     def __init__(self, value, extra):
#         super().__init__(value)
#         self.extra = extra
#
#     def show(self):  # Override
#         return f"{super().show()} - {self.extra}"
# ```
#
# Use inheritance for a genuine **is-a** relationship and shared, substitutable behavior. In a BDD test framework, it can help share API-client behavior, but keep feature steps thin and avoid forcing unrelated API, UI, and database classes into one inheritance tree.
#
# # Basic inheritance
#
# class Parent:
#     def greet(self):
#         return "Hello"
#
#
# class Child(Parent):
#     pass
#
#
# item = Child()
# print(item.greet())  # Hello
#
#
# # A child can add its own behavior
#
# class User:
#     def __init__(self, name):
#         self.name = name
#
#     def describe(self):
#         return f"User: {self.name}"
#
#
# class AdminUser(User):
#     def delete_user(self, username):
#         return f"Deleted {username}"
#
#
# admin = AdminUser("Amit")
# print(admin.describe())           # User: Amit
# print(admin.delete_user("Sam"))   # Deleted Sam
#
#
# # Use super() to initialize the parent class
#
# class User:
#     def __init__(self, name):
#         self.name = name
#
#
# class AdminUser(User):
#     def __init__(self, name, admin_level):
#         super().__init__(name)
#         self.admin_level = admin_level
#
#
# admin = AdminUser("Amit", 2)
# print(admin.name)         # Amit
# print(admin.admin_level)  # 2
#
#
# # Method overriding: the child supplies its own implementation
#
# class Notification:
#     def send(self, message):
#         return f"Sending: {message}"
#
#
# class EmailNotification(Notification):
#     def send(self, message):
#         return f"Sending email: {message}"
#
#
# notice = EmailNotification()
# print(notice.send("Your order shipped"))
#
#
# # Call the parent's method with super() when extending its behavior
#
# class LoggingNotification(Notification):
#     def send(self, message):
#         result = super().send(message)
#         return f"[LOGGED] {result}"
#
#
# print(LoggingNotification().send("Test"))
#
#
# # Class attributes and methods can also be inherited
#
# class APIResource:
#     base_path = "/api"
#
#     @classmethod
#     def full_path(cls, path):
#         return f"{cls.base_path}{path}"
#
#
# class UsersResource(APIResource):
#     base_path = "/users"
#
#
# print(UsersResource.full_path("/123"))  # /users/123
#
#
# # Single inheritance: one child inherits from one parent
#
# class Animal:
#     def breathe(self):
#         return "Breathing"
#
#
# class Dog(Animal):
#     def bark(self):
#         return "Woof"
#
#
# dog = Dog()
# print(dog.breathe())
# print(dog.bark())
#
#
# # Multilevel inheritance: inheritance forms a chain
#
# class Animal:
#     def breathe(self):
#         return "Breathing"
#
#
# class Mammal(Animal):
#     def feed_milk(self):
#         return "Feeding milk"
#
#
# class Dog(Mammal):
#     def bark(self):
#         return "Woof"
#
#
# dog = Dog()
# print(dog.breathe())
# print(dog.feed_milk())
# print(dog.bark())
#
#
# # Hierarchical inheritance: multiple children inherit from one parent
#
# class Payment:
#     def validate(self):
#         return "Payment is valid"
#
#
# class CardPayment(Payment):
#     def pay(self):
#         return "Paid by card"
#
#
# class BankPayment(Payment):
#     def pay(self):
#         return "Paid by bank transfer"
#
#
# print(CardPayment().validate())
# print(BankPayment().pay())
#
#
# # Multiple inheritance: a child inherits from multiple parents
#
# class JSONFormatter:
#     def format(self, data):
#         return {"format": "json", "data": data}
#
#
# class Logger:
#     def log(self, message):
#         print(f"LOG: {message}")
#
#
# class APIHelper(JSONFormatter, Logger):
#     pass
#
#
# helper = APIHelper()
# print(helper.format({"ok": True}))
# helper.log("Request completed")
#
#
# # Method Resolution Order (MRO) determines which inherited method is used
#
# class A:
#     def identify(self):
#         return "A"
#
#
# class B(A):
#     def identify(self):
#         return "B"
#
#
# class C(A):
#     def identify(self):
#         return "C"
#
#
# class D(B, C):
#     pass
#
#
# print(D().identify())  # B
# print(D.mro())
#
#
# # Cooperative super() allows classes in a multiple-inheritance chain
# # to initialize themselves according to the MRO.
#
# class Root:
#     def __init__(self, **kwargs):
#         super().__init__(**kwargs)
#
#
# class HasName(Root):
#     def __init__(self, *, name, **kwargs):
#         self.name = name
#         super().__init__(**kwargs)
#
#
# class HasRole(Root):
#     def __init__(self, *, role, **kwargs):
#         self.role = role
#         super().__init__(**kwargs)
#
#
# class User(HasName, HasRole):
#     def __init__(self, *, name, role):
#         super().__init__(name=name, role=role)
#
#
# user = User(name="Amit", role="admin")
# print(user.name, user.role)
#
#
# # Abstract base classes define methods that child classes must implement.
#
# from abc import ABC, abstractmethod
#
#
# class APIClient(ABC):
#     @abstractmethod
#     def get(self, path):
#         pass
#
#
# class SimpleAPIClient(APIClient):
#     def get(self, path):
#         return f"GET {path}"
#
#
# client = SimpleAPIClient()
# print(client.get("/users"))
#
#
# # PRACTICAL API TEST FRAMEWORK EXAMPLE
# # The base client holds shared request behavior.
# # Resource-specific clients inherit it and define endpoint methods.
#
# class BaseAPIClient:
#     def __init__(self, base_url, token=None):
#         self.base_url = base_url.rstrip("/")
#         self.token = token
#
#     def request(self, method, path, body=None):
#         return {
#             "method": method,
#             "url": f"{self.base_url}{path}",
#             "token": self.token,
#             "body": body,
#         }
#
#
# class UsersAPI(BaseAPIClient):
#     def create_user(self, payload):
#         return self.request("POST", "/users", payload)
#
#     def get_user(self, user_id):
#         return self.request("GET", f"/users/{user_id}")
#
#
# class OrdersAPI(BaseAPIClient):
#     def create_order(self, payload):
#         return self.request("POST", "/orders", payload)
#
#     def get_order(self, order_id):
#         return self.request("GET", f"/orders/{order_id}")
#
#
# users_api = UsersAPI("https://example.test", token="test-token")
# print(users_api.create_user({"name": "Amit"}))
# print(users_api.get_user(123))
#
#
# # Example Behave step definitions.
# # In an actual Behave project, install Behave and import its decorators.
#
# # from behave import given, when, then
# #
# # @given("the user API client is configured")
# # def configure_users_api(context):
# #     context.users_api = UsersAPI(
# #         base_url=context.config.userdata["base_url"],
# #         token=context.config.userdata.get("token"),
# #     )
# #
# # @when("I request user {user_id}")
# # def request_user(context, user_id):
# #     context.response = context.users_api.get_user(user_id)
# #
# # @then("the response should contain the user URL")
# # def check_user_url(context):
# #     assert context.response["url"].endswith("/users/123")
#
#
# # COMPOSITION: use it when one object has or uses another object,
# # rather than being a specialized type of it.
#
# class APIClient:
#     def request(self, method, path):
#         return f"{method} {path}"
#
#
# class UsersAPI:
#     def __init__(self, client):
#         self.client = client
#
#     def get_user(self, user_id):
#         return self.client.request("GET", f"/users/{user_id}")
#
#
# client = APIClient()
# users_api = UsersAPI(client)
# print(users_api.get_user(123))
#
#
# # Check whether an object belongs to a class or its parent
#
# admin = AdminUser("Amit", 2)
# print(isinstance(admin, User))
# print(issubclass(AdminUser, User))
#
#
# # Avoid mutable class attributes for per-object data.
# # This list is shared by every instance of Bad.
#
# class Bad:
#     items = []
#
#
# # Give each instance its own list in __init__ instead.
#
# class Good:
#     def __init__(self):
#         self.items = []
#
#
# first = Good()
# second = Good()
# first.items.append("item")
# print(first.items)   # ['item']
# print(second.items)  # []
# # ```
