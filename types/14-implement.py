from dataclasses import dataclass
from enum import Enum

class OperatingSystem(Enum):
    UBUNTU = "ubuntu"
    ARCH = "arch"
    MACOS = "macos"

@dataclass(frozen=True)
class Person:
    name: str
    age: int
    preferred_operating_system: OperatingSystem


@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: OperatingSystem


def find_possible_laptops(laptops: list[Laptop], person: Person) -> list[Laptop]:
    return [
        laptop
        for laptop in laptops
        if laptop.operating_system == person.preferred_operating_system
    ]

def get_valid_age() -> int:
    while True:
        raw_age = input("Enter the person's age: ").strip()
        try:
            age = int(raw_age)
            if age > 0:
                return age
            print("Age must be a positive number.")
        except ValueError:
            print("Invalid input. Please enter a whole number for age.")

def get_valid_os() -> OperatingSystem:
    valid_options = ", ".join(os.value for os in OperatingSystem)
    while True:
        raw_os = input(
            f"Enter preferred operating system ({valid_options}): "
        ).strip().lower()

        try:
            return OperatingSystem(raw_os)
        except ValueError:
            print(f"Unsupported OS '{raw_os}'. Please choose from: {valid_options}.")

def prompt_new_person() -> Person:
    print("\n--- Add a New Person ---")
    while True:
        name = input("Enter the person's name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    age = get_valid_age()
    preferred_os = get_valid_os()

    return Person(name=name, age=age, preferred_operating_system=preferred_os)

def main() -> None:
    people: list[Person] = [
        Person(name="Imran", age=22, preferred_operating_system=OperatingSystem.UBUNTU),
        Person(name="Eliza", age=34, preferred_operating_system=OperatingSystem.ARCH),
    ]

    laptops: list[Laptop] = [
        Laptop(id=1, manufacturer="Dell", model="XPS", screen_size_in_inches=13, operating_system=OperatingSystem.ARCH),
        Laptop(id=2, manufacturer="Dell", model="XPS", screen_size_in_inches=15, operating_system=OperatingSystem.UBUNTU),
        Laptop(id=3, manufacturer="Dell", model="XPS", screen_size_in_inches=15, operating_system=OperatingSystem.UBUNTU),
        Laptop(id=4, manufacturer="Apple", model="macBook", screen_size_in_inches=13, operating_system=OperatingSystem.MACOS),
    ]

    new_person = prompt_new_person()
    people.append(new_person)
    print(f"Successfully added {new_person.name}!\n")

    for person in people:
        possible_laptops = find_possible_laptops(laptops, person)
        print(f"Possible laptops for {person.name}: {possible_laptops}")

main()

# TASK 14
# The above code currently handles operating systems as strings.
#
# Refactor the code to use enums for operating systems.
#
# Check with mypy and test it to ensure the program still works correctly.
#
# Use the `input` function
# https://docs.python.org/3/library/functions.html#input
# to read a person's name, age, and preferred operating system,
# then add them to the list of people.
#
# Make sure your implementation has a good user experience, and properly validates the inputs, mapping an OS to one of the enum values.
#
# If an operating system can't be matched at all, your script should handle it appropriately and not crash.
