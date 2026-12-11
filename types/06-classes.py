class Person:
    def __init__(
        self, name: str, age: int, preferred_operating_system: str, address: str
    ):
        self.name = name
        self.age = age
        self.preferred_operating_system = preferred_operating_system
        self.address = address


def likes_apple(person: Person) -> bool:
    return person.preferred_operating_system in ["macOS", "iOS"]


imran = Person("Imran", 22, "Ubuntu", "10 Downing Street, London")
print(imran.name)
print(imran.address)

eliza = Person("Eliza", 34, "Arch Linux", "234-244 Stockwell Rd, London")
print(eliza.name)
print(eliza.address)

tom = Person("Tom", 48, "macOS", "Ruislip, London")

for person in [imran, eliza, tom]:
    print(
        f"{person.name} {'likes apples.' if likes_apple(person) else "doesn't like apples."}"
    )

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
# This question is a bit ambiguous. If we are talking about objects and classes in Python, then:
# A class is the blueprint — it defines the fields and behavior once so every copy stays consistent;
# an object is an actual thing built from that blueprint, with its own values.
# Otherwise, if we are talking about objects in JS and classes in Python, then:
# "Objects" (dicts) are quick and flexible but mypy can't see their keys;
# classes are more boilerplate but give mypy a contract so attribute mistakes get caught before you run the code.
