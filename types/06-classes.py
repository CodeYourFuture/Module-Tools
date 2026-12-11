class Person:
    def __init__(self, name: str, age: int, preferred_operating_system: str):
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system

imran = Person("Imran", 22, OperatingSystem.UBUNTU)
print(imran.name)
#print(imran.address)

eliza = Person("Eliza", 34, "Arch Linux")
print(eliza.name)
def likes_apple(person: Person) -> bool:
    return person.preferred_operating_system in [OperatingSystem.MACOS, "iOS"]


print(likes_apple(imran))
print(likes_apple(Person("Sisay", 30, OperatingSystem.MACOS)))
#print(eliza.address)

# TASK 6.1:
# Run mypy and fix any errors.

# TASK 6.2:
# Create a new function in this file called likes_apple
# It should take a person as parameter
# It returns true if the preferred operating system is OperatingSystem.MACOS or "iOS"
# It should return false for any other preferred os
# Add all the appropriate type annotations and test it has no errors in mypy

# TASK 6.3:
# Compare objects and classes
# What are some advantages and disadvantages of each?
# Answers:
# Compare:
# An Object is an open bag: it can hold any keys.
# A class is a template: every instance has the same properties (name, age, os).
#
# Dictionary (object):
#   Advantages: quick to write, very flexible, you can add any key any time.
#   Disadvantages: mypy can't check the keys, so a missing key (like "address")
#   only crashes when the code runs (KeyError).
#
# Class:
#   Advantages: mypy knows what every instance has, so it catches mistakes
#   (like .address) before running. You can add methods to it.
#   Disadvantages: more code to write first (class, __init__), and less flexible.