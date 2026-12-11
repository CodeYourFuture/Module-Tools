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
    possible_laptops = []
    for laptop in laptops:
        if laptop.operating_system == person.preferred_operating_system:
            possible_laptops.append(laptop)
    return possible_laptops


def get_operating_system() -> OperatingSystem | None:
    print("\nAvailable operating systems:")

    for os in OperatingSystem:
        print(f"- {os.value}")

    user_input_os = input("Preferred operating system: ").strip().lower()

    if "ubuntu" in user_input_os:
        user_input_os = "ubuntu"
    elif "arch" in user_input_os:
        user_input_os = "arch"
    elif "macos" in user_input_os:
        user_input_os = "macos"
    try:
        return OperatingSystem(user_input_os)

    except ValueError:
        print("Sorry, that operating system is not supported.")
        return None


def get_person() -> Person | None:
    name = input("\nEnter your name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return None

    try:
        age = int(input("Enter your age: "))
        if age < 0:
            print("Age cannot be negative.")
            return None
    except ValueError:
        print("Please enter a valid number for your age.")
        return None

    preferred_os = get_operating_system()

    if preferred_os is None:
        return None

    return Person(name=name, age=age, preferred_operating_system=preferred_os)


people = [
    Person("Imran", 22, OperatingSystem.UBUNTU),
    Person("Eliza", 34, OperatingSystem.ARCH),
]

laptops = [
    Laptop(1, "Dell", "XPS", 13, OperatingSystem.ARCH),
    Laptop(2, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
    Laptop(3, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
    Laptop(4, "Apple", "MacBook", 13, OperatingSystem.MACOS),
]

for person in people:
    possible_laptops = find_possible_laptops(laptops, person)
    print(f"Possible laptops for {person.name}: {possible_laptops}")


new_person = get_person()

if new_person is not None:
    people.append(new_person)

for person in people:
    possible_laptops = find_possible_laptops(laptops, person)

    if possible_laptops:
        print(f"\nPossible laptops for {person.name}: {possible_laptops}")
    else:
        print("No matching laptops found.")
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
