# TASK 9
#
# Having done some research on encapsulation, think about the benefits.
#
# Think of some examples and in your own words write down some benefits and trade-offs of using encapsulation in classes:
# Benefits:
# - We can change the internal implementation of a class without changing the external code that uses it. Like in the is_adult() method in 08-implement.py
# - Greater protection on how properties get modified. Helps avoid invalid data
# - Methods can be reused in different parts of the program
# - The code using the class does not need to know how the methods work internally

# Trade-offs:
# - Writing all methods to access or modify properties can make the code longer
# - Simple programs could become unnecessarily complicated
# - External code will have restrictions on how it can access and modify an object's data

# STRETCH TASK 9.1
#
# In the following  class, make the name property private
# Add a `get_name()` method to allow read-only access.

class Person:
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age

    def is_adult(self):
      return self.__age >= 18

    def get_name(self):
       return self.__name

imran = Person("Imran", 22)
print(imran.get_name()) # works and prints Imran
# print(imran.__name) # fails
# print(imran.name) # fails
# print(imran.age) # fails
# print(imran.__age) # fails
print(imran.is_adult()) # works and prints True

eliza = Person("Eliza", 12)
print(eliza.get_name()) # works and prints Eliza
# print(eliza.__name) # fails
# print(eliza.name) # fails
# print(eliza.age) # fails
# print(imran.__age) # fails
print(eliza.is_adult()) # works and prints False
