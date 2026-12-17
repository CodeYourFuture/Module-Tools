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
class Dinosaur:
    name: str
    size: str
    diet: str
    is_extinct: bool
    has_feathers: bool | None
    can_fly: bool | None

    def format_status(self) -> str:
        if self.is_extinct:
            return "extinct"
        return "extant"

    
    def __str__(self) -> str:
        return f"{self.name} ({self.format_status()})"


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


maniraptora = Dinosaur(name="Maniraptora", size="variable", diet="variable", is_extinct=False, has_feathers=None, can_fly=None)
velociraptor = Dinosaur(name="Velociraptor Mongoliensis", size="medium", diet="carnivore", is_extinct=True, has_feathers=True, can_fly=False)
chicken = Dinosaur(name="Gallus Domesticus", size="small", diet="omnivore", is_extinct=False, has_feathers=True, can_fly=False)
magpie = Dinosaur(name="Eurasian Magpie", size="small", diet="omnivore", is_extinct=False, has_feathers=True, can_fly=True)

dinosaur_tree = Tree[Dinosaur](parent=maniraptora, children=[velociraptor, chicken, magpie])


family_tree.print_tree()
species_tree.print_tree()
dinosaur_tree.print_tree()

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

# STRETCH TASK 12.2
#
# Think of another type of data that can be organised into a tree.
#
# Add a new class for this, instantiate some variables, and have the existing `Tree` class print it out.
