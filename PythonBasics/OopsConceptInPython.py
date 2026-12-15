# # OOP in Python
#
# **Object-Oriented Programming (OOP)** organizes code into objects. An object combines:
#
# - **Data** — attributes or state
# - **Behavior** — methods or actions
# - **Identity** — which object it represents
#
# ```python
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def apply_discount(self, discount):
#         return self.price - (self.price * discount / 100)
#
#
# laptop = Product("Laptop", 1000)
# print(laptop.apply_discount(10))  # 900.0
# ```
#
# ## 1. Class and Object
#
# A **class** is a blueprint. An **object** is an instance of that blueprint.
#
# ```python
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        # return f"{self.name} - {self.email}"
        return (self.name + " - " + self.email)


user = User("Amit", "amit@example.com")
print(user.display())
# ```
#
# - `__init__` initializes an object.
# - `self` refers to the current object.
# - `user` is an instance of `User`.
#
# ## 2. Encapsulation
#
# Encapsulation protects and controls access to an object's data.
#
# ```python
# class BankAccount:
#     def __init__(self, balance):
#         self._balance = balance
#         self.__account_number = "123456"
#
#     @property
#     def balance(self):
#         return self._balance
#
#     def deposit(self, amount):
#         if amount <= 0:
#             raise ValueError("Deposit must be positive")
#
#         self._balance += amount
#
#
# account = BankAccount(1000)
# account.deposit(500)
#
# print(account.balance)  # 1500
# ```
#
# Python uses conventions:
#
# - `balance` — public
# - `_balance` — protected, intended for internal use
# - `__account_number` — private name mangling
#
# Access private data only if there is a genuine reason:
#
# ```python
# print(account.__dict__)  # Not recommended for normal use
# ```
#
# ## 3. Abstraction
#
# Abstraction exposes essential operations and hides implementation details.
#
# ```python
# from abc import ABC, abstractmethod
#
#
# class APIClient(ABC):
#     @abstractmethod
#     def get(self, url):
#         pass
#
#     @abstractmethod
#     def post(self, url, body):
#         pass
# ```
#
# An abstract class cannot be instantiated:
#
# ```python
# client = APIClient()  # TypeError
# ```
#
# A subclass must implement all abstract methods:
#
# ```python
# import requests
#
#
# class RequestsAPIClient(APIClient):
#     def get(self, url):
#         return requests.get(url)
#
#     def post(self, url, body):
#         return requests.post(url, json=body)
# ```
#
# ## 4. Inheritance
#
# Inheritance allows a class to reuse another class's behavior.
#
# ```python
# class Vehicle:
#     def __init__(self, brand):
#         self.brand = brand
#
#     def start(self):
#         return "Vehicle started"
#
#
# class Car(Vehicle):
#     def __init__(self, brand, model):
#         super().__init__(brand)
#         self.model = model
#
#     def start(self):
#         return f"{self.brand} {self.model} started"
#
#
# car = Car("Toyota", "Camry")
# print(car.start())
# ```
#
# `super()` calls the parent class.
#
# ### Multiple Inheritance
#
# ```python
# class HasCamera:
#     def take_photo(self):
#         return "Photo taken"
#
#
# class Phone:
#     def call(self):
#         return "Calling"
#
#
# class Smartphone(Phone, HasCamera):
#     pass
# ```
#
# Prefer composition over complex inheritance hierarchies.
#
# ## 5. Polymorphism
#
# Different classes expose the same interface:
#
# ```python
# class ChromeBrowser:
#     def open(self):
#         return "Opening Chrome"
#
#
# class FirefoxBrowser:
#     def open(self):
#         return "Opening Firefox"
#
#
# def open_browser(browser):
#     print(browser.open())
#
#
# open_browser(ChromeBrowser())
# open_browser(FirefoxBrowser())
# ```
#
# Both objects provide `open()`, even though they perform it differently.
#
# ### Method Overriding
#
# ```python
# class Employee:
#     def calculate_salary(self):
#         return 30000
#
#
# class Manager(Employee):
#     def calculate_salary(self):
#         return 50000
#
#
# employee = Employee()
# manager = Manager()
#
# print(employee.calculate_salary())
# print(manager.calculate_salary())
# ```
#
# Python does not use Java-style method overloading. It normally uses default arguments or `*args`.
#
# ```python
# class Calculator:
#     def add(self, a, b=0):
#         return a + b
# ```
#
# ## 6. Composition
#
# Composition builds a class using other objects.
#
# ```python
# class Address:
#     def __init__(self, city, country):
#         self.city = city
#         self.country = country
#
#
# class Customer:
#     def __init__(self, name, address):
#         self.name = name
#         self.address = address
#
#
# address = Address("Mumbai", "India")
# customer = Customer("Amit", address)
#
# print(customer.address.city)
# ```
#
# Composition represents **has-a**, while inheritance represents **is-a**:
#
# - A `Customer` has an `Address`.
# - A `Manager` is an `Employee`.
#
# ## 7. Aggregation
#
# Aggregation is composition where contained objects can exist independently.
#
# ```python
# class Department:
#     def __init__(self, name):
#         self.name = name
#
#
# class Company:
#     def __init__(self, departments):
#         self.departments = departments
# ```
#
# Departments could continue to exist outside the company.
#
# ## 8. Association
#
# Association means objects are related without strong ownership.
#
# ```python
# class Doctor:
#     def prescribe(self, patient):
#         return f"Prescription for {patient.name}"
#
#
# class Patient:
#     def __init__(self, name):
#         self.name = name
# ```
#
# ## 9. Dependency
#
# A class depends on another object supplied from outside.
#
# ```python
# class OrderService:
#     def __init__(self, api_client):
#         self.api_client = api_client
#
#     def place_order(self, order):
#         return self.api_client.post("/orders", order)
# ```
#
# This improves testability because a fake client can replace the real one.
#
# ## 10. Class and Instance Attributes
#
# ```python
# class Employee:
#     company_name = "TechCorp"
#
#     def __init__(self, name):
#         self.name = name
# ```
#
# - `company_name` belongs to the class.
# - `name` belongs to each instance.
#
# ```python
# employee1 = Employee("Amit")
# employee2 = Employee("Nitin")
#
# print(employee1.company_name)
# print(employee2.name)
# ```
#
# ## 11. Static Methods
#
# Static methods do not receive `self` or `cls`.
#
# ```python
# class Validator:
#     @staticmethod
#     def is_positive(number):
#         return number > 0
#
#
# print(Validator.is_positive(10))
# ```
#
# ## 12. Class Methods
#
# Class methods receive the class as `cls`.
#
# ```python
# class Employee:
#     company = "TechCorp"
#
#     @classmethod
#     def get_company(cls):
#         return cls.company
# ```
#
# ## 13. Properties
#
# Properties allow controlled attribute access.
#
# ```python
# class Temperature:
#     def __init__(self, celsius):
#         self._celsius = celsius
#
#     @property
#     def celsius(self):
#         return self._celsius
#
#     @celsius.setter
#     def celsius(self, value):
#         if value < -273:
#             raise ValueError("Below absolute zero")
#
#         self._celsius = value
# ```
#
# ## 14. Special Methods
#
# Python special methods customize built-in behavior.
#
# ```python
# class Money:
#     def __init__(self, amount):
#         self.amount = amount
#
#     def __str__(self):
#         return f"${self.amount}"
#
#     def __repr__(self):
#         return f"Money(amount={self.amount})"
#
#     def __eq__(self, other):
#         return isinstance(other, Money) and self.amount == other.amount
#
#     def __add__(self, other):
#         return Money(self.amount + other.amount)
# ```
#
# Examples:
#
# ```python
# print(Money(100))                 # $100
# print(Money(100) + Money(50))    # $150
# print(Money(100) == Money(100))  # True
# ```
#
# Common special methods:
#
# | Method | Purpose |
# |---|---|
# | `__init__` | Object initialization |
# | `__str__` | Human-readable string |
# | `__repr__` | Developer-readable string |
# | `__eq__` | Equality comparison |
# | `__len__` | `len(object)` |
# | `__getitem__` | Indexing |
# | `__enter__` | Context manager entry |
# | `__exit__` | Context manager exit |
#
# ## 15. Data Classes
#
# Data classes reduce boilerplate for data containers.
#
# ```python
# from dataclasses import dataclass
#
#
# @dataclass
# class LoginRequest:
#     username: str
#     password: str
# ```
#
# ## 16. SOLID Principles
#
# SOLID principles are useful in test-framework design.
#
# | Principle | Meaning |
# |---|---|
# | S — Single Responsibility | One class should have one primary purpose |
# | O — Open/Closed | Extend behavior without modifying existing code |
# | L — Liskov Substitution | A subclass should work wherever the base class is accepted |
# | I — Interface Segregation | Prefer small interfaces over one large interface |
# | D — Dependency Inversion | Depend on abstractions, not concrete implementations |
#
# Example:
#
# ```python
# class APIClientInterface(ABC):
#     @abstractmethod
#     def send(self, method, url, body=None):
#         pass
# ```
#
# # OOP in a BDD Cucumber/Python Framework
#
# A common Python BDD framework is **Behave**.
#
# Recommended structure:
#
# ```text
# project/
# ├── features/
# │   ├── api/
# │   │   ├── users.feature
# │   │   └── orders.feature
# │   ├── ui/
# │   │   └── login.feature
# │   └── steps/
# │       ├── api_steps.py
# │       └── ui_steps.py
# ├── pages/
# │   ├── login_page.py
# │   └── dashboard_page.py
# ├── clients/
# │   ├── base_api_client.py
# │   └── users_api.py
# ├── models/
# │   ├── user.py
# │   └── order.py
# ├── utilities/
# │   └── config.py
# ├── environment.py
# └── requirements.txt
# ```
#
# ## 1. API Feature
#
# ```gherkin
# Feature: User API
#
#   Scenario: Create a user
#     Given the API is available
#     And I have valid user details
#     When I create the user
#     Then the response status should be 201
#     And the response should contain the created user
# ```
#
# ## 2. API Client Abstraction
#
# ```python
# # clients/base_api_client.py
# import requests
#
#
# class BaseAPIClient:
#     def __init__(self, base_url):
#         self.base_url = base_url.rstrip("/")
#         self.session = requests.Session()
#
#     def send(self, method, path, body=None, headers=None):
#         url = f"{self.base_url}{path}"
#
#         response = self.session.request(
#             method=method,
#             url=url,
#             json=body,
#             headers=headers,
#             timeout=30
#         )
#
#         response.raise_for_status()
#         return response
# ```
#
# Encapsulation keeps request and timeout behavior in one place.
#
# ## 3. Domain API Object
#
# ```python
# # clients/users_api.py
# from clients.base_api_client import BaseAPIClient
#
#
# class UsersAPI(BaseAPIClient):
#     def create_user(self, body):
#         return self.send("POST", "/users", body)
#
#     def get_user(self, user_id):
#         return self.send("GET", f"/users/{user_id}")
#
#     def update_user(self, user_id, body):
#         return self.send("PUT", f"/users/{user_id}", body)
#
#     def delete_user(self, user_id):
#         return self.send("DELETE", f"/users/{user_id}")
# ```
#
# This is an API-specific abstraction. Steps should not contain raw requests repeatedly.
#
# ## 4. Data Model
#
# ```python
# # models/user.py
# from dataclasses import dataclass
#
#
# @dataclass
# class User:
#     name: str
#     email: str
#     role: str = "customer"
#
#     def to_dict(self):
#         return {
#             "name": self.name,
#             "email": self.email,
#             "role": self.role
#         }
# ```
#
# Usage:
#
# ```python
# user = User("Amit", "amit@example.com")
# response = users_api.create_user(user.to_dict())
# ```
#
# ## 5. Behave Step Definitions
#
# ```python
# # features/steps/api_steps.py
# from behave import given, when, then
# from clients.users_api import UsersAPI
# from models.user import User
#
#
# @given("the API is available")
# def check_api(context):
#     context.users_api = UsersAPI(context.config.userdata["base_url"])
#
#
# @given("I have valid user details")
# def create_user_details(context):
#     context.user = User(
#         name="Amit",
#         email="amit@example.com",
#         role="customer"
#     )
#
#
# @when("I create the user")
# def create_user(context):
#     context.response = context.users_api.create_user(
#         context.user.to_dict()
#     )
#
#
# @then("the response status should be {status:d}")
# def verify_status(context, status):
#     assert context.response.status_code == status
#
#
# @then("the response should contain the created user")
# def verify_created_user(context):
#     body = context.response.json()
#
#     assert body["name"] == context.user.name
#     assert body["email"] == context.user.email
# ```
#
# The step module is procedural, while the framework classes remain object-oriented.
#
# ## 6. Behave Context
#
# Behave's `context` provides shared scenario state.
#
# ```python
# @given("I authenticate as an administrator")
# def authenticate(context):
#     context.auth_token = "test-token"
#
#
# @when("I retrieve users")
# def retrieve_users(context):
#     context.response = context.users_api.get_user(
#         context.auth_token
#     )
# ```
#
# Do not store scenario state on global variables.
#
# ## 7. Inheritance in API Clients
#
# ```python
# class AdminUsersAPI(UsersAPI):
#     def get_all_users(self):
#         return self.send("GET", "/admin/users")
#
#
# class CustomerAPI(UsersAPI):
#     def get_profile(self):
#         return self.send("GET", "/customer/profile")
# ```
#
# Avoid inheritance if the relationship is only **uses-a**. Composition is often cleaner.
#
# ## 8. Interface for API Clients
#
# ```python
# from abc import ABC, abstractmethod
#
#
# class UsersService(ABC):
#     @abstractmethod
#     def create_user(self, user):
#         pass
#
#     @abstractmethod
#     def get_user(self, user_id):
#         pass
# ```
#
# Both real and fake implementations can satisfy this contract:
#
# ```python
# class FakeUsersService(UsersService):
#     def __init__(self):
#         self.created_users = []
#
#     def create_user(self, user):
#         self.created_users.append(user)
#         return {"id": 1, **user}
#
#
#     def get_user(self, user_id):
#         return self.created_users[user_id - 1]
# ```
#
# This is useful for isolated component tests.
#
# ## 9. Environment Setup and Cleanup
#
# ```python
# # environment.py
# def before_all(context):
#     context.base_url = context.config.userdata.get(
#         "base_url",
#         "https://api.example.com"
#     )
#
#
# def before_scenario(context, scenario):
#     context.scenario = scenario
#     context.created_user_ids = []
#
#
# def after_scenario(context, scenario):
#     for user_id in getattr(context, "created_user_ids", []):
#         users_api = UsersAPI(context.base_url)
#         users_api.delete_user(user_id)
# ```
#
# Use cleanup hooks to keep scenarios independent.
#
# ## 10. Front-End Page Object Model
#
# Page Object Model separates Selenium behavior from Gherkin steps.
#
# ```python
# # pages/login_page.py
# from selenium.webdriver.common.by import By
#
#
# class LoginPage:
#     def __init__(self, driver):
#         self.driver = driver
#         self.username = (By.ID, "username")
#         self.password = (By.ID, "password")
#         self.login_button = (By.ID, "login")
#
#     def open(self, base_url):
#         self.driver.get(base_url + "/login")
#         return self
#
#     def enter_username(self, username):
#         self.driver.find_element(*self.username).send_keys(username)
#         return self
#
#     def enter_password(self, password):
#         self.driver.find_element(*self.password).send_keys(password)
#         return self
#
#     def login(self):
#         self.driver.find_element(*self.login_button).click()
# ```
#
# Use fluent behavior in UI tests:
#
# ```python
# login_page.open(base_url)
# login_page.enter_username("admin")
# login_page.enter_password("password")
# login_page.login()
# ```
#
# UI step definitions:
#
# ```gherkin
# Scenario: Login with valid credentials
#   Given the browser is open
#   And I am on the login page
#   When I enter valid login credentials
#   Then I should see the dashboard
# ```
#
# ```python
# from pages.login_page import LoginPage
#
#
# @given("I am on the login page")
# def open_login(context):
#     context.login_page = LoginPage(context.driver)
#     context.login_page.open(context.base_url)
#
#
# @when("I enter valid login credentials")
# def login(context):
#     context.login_page \
#         .enter_username("admin") \
#         .enter_password("password") \
#         .login()
# ```
#
# ## 11. Component Abstraction for Frontend
#
# ```python
# class BasePage:
#     def __init__(self, driver):
#         self.driver = driver
#
#     def find(self, locator):
#         return self.driver.find_element(*locator)
#
#     def click(self, locator):
#         self.find(locator).click()
# ```
#
# ```python
# from pages.base_page import BasePage
# from selenium.webdriver.common.by import By
#
#
# class DashboardPage(BasePage):
#     welcome_message = (By.ID, "welcome")
#
#     def get_welcome_message(self):
#         return self.find(self.welcome_message).text
# ```
#
# ## 12. Backend/Database Wrapper
#
# ```python
# class UserRepository:
#     def __init__(self, connection):
#         self.connection = connection
#
#     def find_by_email(self, email):
#         cursor = self.connection.cursor()
#         cursor.execute(
#             "SELECT id, name, email FROM users WHERE email = %s",
#             (email,)
#         )
#         return cursor.fetchone()
#
#     def delete_by_email(self, email):
#         cursor = self.connection.cursor()
#         cursor.execute(
#             "DELETE FROM users WHERE email = %s",
#             (email,)
#         )
#         self.connection.commit()
# ```
#
# Database setup belongs in a separate repository or fixture class rather than Gherkin steps.
#
# ## 13. Service Layer
#
# For API, UI, and backend validation, use a service layer.
#
# ```python
# class UserTestService:
#     def __init__(self, users_api, user_repository):
#         self.users_api = users_api
#         self.user_repository = user_repository
#
#     def create_and_verify_user(self, user):
#         response = self.users_api.create_user(user.to_dict())
#
#         if response.status_code != 201:
#             raise AssertionError(
#                 f"Expected 201, got {response.status_code}"
#             )
#
#         body = response.json()
#         stored_user = self.user_repository.find_by_email(user.email)
#
#         assert stored_user is not None
#         assert body["email"] == stored_user[2]
#
#         return body
# ```
#
# This reduces repeated setup and combines API and backend verification.
#
# # Complete API Scenario Example
#
# Feature:
#
# ```gherkin
# Feature: Order management
#
#   Scenario: Create an order
#     Given I authenticate as "admin"
#     And I have an order for "Laptop" costing 1000
#     When I create the order
#     Then the order API should return 201
#     And the order should exist in the database
# ```
#
# API client:
#
# ```python
# class OrdersAPI(BaseAPIClient):
#     def create_order(self, body):
#         return self.send("POST", "/orders", body)
# ```
#
# Order model:
#
# ```python
# @dataclass
# class Order:
#     product: str
#     amount: float
#     quantity: int = 1
#
#     def to_dict(self):
#         return {
#             "product": self.product,
#             "amount": self.amount,
#             "quantity": self.quantity
#         }
# ```
#
# Step definitions:
#
# ```python
# @given('I authenticate as "{role}"')
# def authenticate(context, role):
#     context.auth_token = "test-token"
#     context.orders_api = OrdersAPI(context.base_url)
#
#
# @given('I have an order for "{product}" costing {amount:d}')
# def prepare_order(context, product, amount):
#     context.order = Order(product, amount)
#
#
# @when("I create the order")
# def create_order(context):
#     context.response = context.orders_api.create_order(
#         context.order.to_dict()
#     )
#
#
# @then("the order API should return {status:d}")
# def check_order_status(context, status):
#     assert context.response.status_code == status
#
#
# @then("the order should exist in the database")
# def check_database(context):
#     order_id = context.response.json()["id"]
#
#     with context.database.cursor() as cursor:
#         cursor.execute(
#             "SELECT product FROM orders WHERE id = %s",
#             (order_id,)
#         )
#
#         row = cursor.fetchone()
#
#     assert row is not None
#     assert row[0] == context.order.product
# ```
#
# # Recommended Test Framework Split
#
# | Layer | Responsibility | OOP Example |
# |---|---|---|
# | Feature files | Business behavior | Gherkin scenarios |
# | Step definitions | Translate Gherkin to code | Thin methods |
# | API clients | HTTP operations | `UsersAPI`, `OrdersAPI` |
# | Page Objects | UI interactions | `LoginPage`, `DashboardPage` |
# | Models | Request and response data | `User`, `Order` |
# | Repository | Database operations | `UserRepository` |
# | Service | Complex test workflow | `UserTestService` |
# | Environment/hooks | Suite setup and cleanup | `before_all`, `after_scenario` |
#
# # Practical Recommendations
#
# 1. **Keep feature files business-readable.**
# 2. **Keep step definitions thin.** They should call objects, not perform all implementation logic.
# 3. **Use API client classes for HTTP.** Do not repeat `requests.post()` in every step.
# 4. **Use data classes for payloads and responses.**
# 5. **Use Page Object Model for the 20% UI testing.**
# 6. **Use repository classes for database checks.**
# 7. **Use the Behave `context` for scenario state, not global state.**
# 8. **Use dependency injection when the real API or browser should be replaceable.**
# 9. **Clean up created data in `after_scenario` hooks.**
# 10. **Prefer composition for API services and page objects.**
# 11. **Avoid inheritance solely for code reuse.**
# 12. **Keep setup, assertions, and cleanup separate.**
#
# A strong architecture for this distribution is roughly:
#
# ```text
# 70% API client and API assertion classes
# 20% Page Object classes
# 10% repository and backend service classes
# ```
