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

# There's an issues with members list which includes a pet, instance of Animal class,
# and not of Person. When in line 28 is printed out child.age, that `child` variable has
# as the last value of the family.members a pet, which doesn't have an attribute `age`.
# Therefore, we are getting `AttributeError: 'Animal' object has no attribute 'age'`.
# Mypy doesn't catch this because there's no definition of the object class  of the
# elements inside of the members list.
# Following the instructions, I've changed the FamilyTree attribute:
# `members: list[Person]`, so that mypy could catch the bug of an object that
# doesn't correspond to Person type (class).
