class Person:
    def __init__(self, name: str, age: int, preferred_operating_system: str, address: str):
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system
        self.address = address

imran = Person("Imran", 22, "Ubuntu", "London")
print(imran.name)
print(imran.address)

eliza = Person("Eliza", 34, "Arch Linux", "Manchester")
print(eliza.name)
print(eliza.address)

rob = Person("Robert", 34, "macOS", "Oxford")
print(rob.name)
print(rob.address)

def likes_apple(person: Person):
    if person.preferred_operating_system == "macOS" or person.preferred_operating_system == "iOS":
        return True
    return False


print(likes_apple(imran))
print(likes_apple(eliza))
print(likes_apple(rob))

# TASK 6.1:
# Run mypy and fix any errors.

# TASK 6.2:
# Create a new function in this file called likes_apple
# It should take a person as parameter
# It returns true if the preferred operating system is "macOS" or "iOS"
# It should return false for any other preferred os
# Add all the appropriate type annotations and test it has no errors in mypy

# TASK 6.3:
# Compare objects and classes
# What are some advantages and disadvantages of each?

# A class is a template for creating an object, from which we can create as many objects as we want.
# When creating a class, we define a new type of object, with specific attributes and methods.
# An object is an instance of a class that can use said attributes and methods.
