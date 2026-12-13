# TASK 9
#
# Having done some research on encapsulation, think about the benefits.
#
# Think of some examples and in your own words write down some benefits and trade-offs of using encapsulation in classes:
#
## Example: a cash machine. You use the buttons (public), but the money
# and wiring are hidden inside (private).
#
# Benefits:
# - Private data is protected: in the class below, age is private (__age),
#   so other code can't read or change it directly. But name is still public,
#   so imran.name = "Eliza" would still work. If name were private too, with a
#   get_name() method, that accident would be impossible.
# - The inside can change (be faster, store data differently) without breaking other people's code.
# - Users only need to learn the public methods, not how it works inside.
# - Easier to test: only test the public methods.
#
# Trade-offs:
# - More code to write (extra methods like get_name()).
# - Less flexible: you can't quickly reach in and read or change the data.
#

# STRETCH TASK 9.1
#
# In the following  class, make the name property private
# Add a `get_name()` method to allow read-only access.

class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.__age = age

    def is_adult(self):
      return self.__age >= 18

imran = Person("Imran", 22)
print(imran.name)
print(imran.age) # fails
print(imran.__age) # fails
print(imran.is_adult()) # works and prints True

eliza = Person("Eliza", 12)
print(eliza.name)
print(eliza.age) # fails
print(imran.__age) # fails
print(eliza.is_adult()) # works and prints False
