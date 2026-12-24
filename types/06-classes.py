class Person:
    def __init__(self, name: str, age: int, preferred_operating_system: str, address: str | None = None):
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system
        self.address = address


def likes_apple(person: Person) -> bool:
    if (person.preferred_operating_system == "macOS" or person.preferred_operating_system == "iOS"):
        return True
    else:
        return False

imran = Person("Imran", 22, "Ubuntu")
print(imran.name)
print(imran.address)

eliza = Person("Eliza", 34, "Arch Linux")
print(eliza.name)
print(eliza.address)

# TASK 6.1:
# Run mypy and fix any errors.

# TASK 6.2:
# Create a new function in this file called likes_apple
# It should take a person as parameter
# It returns true if the preferred operating system is "macOS" or "iOS"
# It should return false for any other preferred os
# Add all the appropriate type annotations and test it has no errors in mypy
print(likes_apple(eliza))

# TASK 6.3:
# Compare objects and classes
# What are some advantages and disadvantages of each?

# Class = blueprint, Object = instance of class
# Class requires class and init but can create multiple instances of the class
# Every object takes up memory but each object is independent
