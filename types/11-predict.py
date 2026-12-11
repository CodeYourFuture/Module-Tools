from dataclasses import dataclass

@dataclass(frozen=True)
class Animal:
    name: str
    species: str

@dataclass(frozen=True)
class Person:
    name: str
    age: int

@dataclass(frozen=True)
class FamilyTree:
    parent: Person
    members: list[Person]

pet = Animal(name="Gromit", species="Dog")
fatma = Person(name="Fatma", age=4)
aisha = Person(name="Aisha", age=6)
imran = Person(name="Imran", age=30)

family = FamilyTree(parent=imran, members=[fatma, aisha, pet])

def print_family_tree(family: FamilyTree):
    print(family.parent.name)
    for child in family.members:
        print(f"{child.name} ({child.age} years old)")

print_family_tree(family)

# TASK 11
# There is a bug in this code. Can you spot it?
# Run your code through mypy. Does mypy spot it?
# Offer an explanation for what is happening.
# Answers:
# The bug: the pet (an Animal) is in the family members, but Animals have no age,
# so printing child.age crashes with AttributeError.
# mypy did NOT spot it at first, because "members: list" can hold anything.
# After changing it to "members: list[Person]", mypy spots it:
# "List item 2 has incompatible type Animal; expected Person".