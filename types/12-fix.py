from dataclasses import dataclass

@dataclass(frozen=True)
class Animal:
    name: str
    size: str

    def __str__(self) -> str:
        return f"{self.name} ({self.size} size)"

@dataclass(frozen=True)
class Person:
    name: str
    age: int

    def __str__(self) -> str:
        return f"{self.name} ({self.age} years old)"

@dataclass(frozen=True)
class Tree[T]:
    parent: T
    children: list[T]

    def print_tree(self) -> None:
        print(self.parent)
        for child in self.children:
            print(f"- {child}")

fatma = Person(name="Fatma", age=4)
aisha = Person(name="Aisha", age=6)
imran = Person(name="Imran", age=30)
family_tree = Tree[Person](parent=imran, children=[fatma, aisha])

cats = Animal(name="Cat", size="Small")
dogs = Animal(name="Dog", size="Medium")
mammals = Animal(name="Mammals", size="Variable")
species_tree = Tree[Animal](parent=mammals, children=[cats, dogs])

family_tree.print_tree()
species_tree.print_tree()

# TASK 12:
# We are going to improve the printing in the above code.
#
# Experiment with mypy and make sure that the family tree only takes `Person` types and the species tree only takes `Animal` types.
#
# Currently the `Tree.print_tree()` method doesn't look very pretty.
#
# Update the code, adding `__str__()` methods in Animal and Person to allow the `Tree.print_tree()` method to display an output that looks like this:
#
# ```
# Imran (30 years old)
# - Fatma (4 years old)
# - Aisha (6 years old)
# Mammals (Variable size)
# - Cat (Small size)
# - Dog (Medium size)
# ```
# I tried adding cats to Tree[Person] and fatma to Tree[Animal].
# Mypy gave me an error for both because the items were the wrong type.
# Python uses __str__ to get the text to display for each person or animal.

# STRETCH TASK 12.2
#
# Think of another type of data that can be organised into a tree.
#
# Add a new class for this, instantiate some variables, and have the existing `Tree` class print it out.

@dataclass(frozen=True)
class Folder:
    name: str

    def __str__(self) -> str:
        return self.name

projects = Folder("Projects")
python_folder = Folder("Python")
javascript_folder = Folder("JavaScript")
folder_tree = Tree[Folder](parent=projects, children=[python_folder, javascript_folder])

folder_tree.print_tree()