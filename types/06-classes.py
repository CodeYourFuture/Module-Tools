class Person:
    def __init__(self, name: str, age: int, preferred_operating_system: str) -> None:
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system


def likes_apple(person: Person) -> bool:
    return person.preferred_operating_system in ("macOS", "iOS")

imran = Person("Imran", 22, "Ubuntu")
print(imran.name)

eliza = Person("Eliza", 34, "Arch Linux")
print(eliza.name)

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

# A dictionary is quick to make, but a missing key can surprise you at runtime.
# A class takes more setup, but it gives every Person the same fields so mypy can catch typos.
