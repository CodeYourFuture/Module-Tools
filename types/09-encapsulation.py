# TASK 9
#
# Having done some research on encapsulation, think about the benefits.
#
# Think of some examples and in your own words write down some benefits and trade-offs of using encapsulation in classes:
#
# Encapsulation lets a class control how its data is used.
# For example, I can use is_adult() to check if someone is an adult.
# I can change how that check works inside the class and still call it the same way.
# The trade-off is that I might need to write extra methods to let people read or change the data.

# STRETCH TASK 9.1
#
# In the following  class, make the name property private
# Add a `get_name()` method to allow read-only access.

class Person:
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age

    def get_name(self) -> str:
        return self.__name

    def is_adult(self):
      return self.__age >= 18

imran = Person("Imran", 22)
print(imran.get_name())
# print(imran.age) # fails
# print(imran.__age) # fails
print(imran.is_adult()) # works and prints True

eliza = Person("Eliza", 12)
print(eliza.get_name())
# print(eliza.age) # fails
# print(eliza.__age) # fails
print(eliza.is_adult()) # works and prints False