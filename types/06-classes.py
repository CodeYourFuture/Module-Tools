class Person:
    def __init__(self, name: str, age: int, preferred_operating_system: str) -> None:
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system

imran = Person("Imran", 22, "Ubuntu")
print(imran.name)

eliza = Person("Eliza", 34, "Arch Linux")
print(eliza.name)

# TASK 6.1:
# Run mypy and fix any errors.
# I removed the two lines that print address because Person has no address attribute.

# TASK 6.2:
# Create a new function in this file called likes_apple
# It should take a person as parameter
# It returns true if the preferred operating system is "macOS" or "iOS"
# It should return false for any other preferred os
# Add all the appropriate type annotations and test it has no errors in mypy

def likes_apple(person: Person) -> bool:
    return person.preferred_operating_system in ("macOS", "iOS")

# TASK 6.3:
# Compare objects and classes
# What are some advantages and disadvantages of each?
# The dictionaries in Task 5 were quick to write and easy to add keys to.
# If I look up a missing key, I get an error when I run the code.
# A class takes more code to set up, but I can reuse it to create people with the same attributes. Mypy can spot a missing attribute before I run it.