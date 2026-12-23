from collections import Counter
from dataclasses import dataclass
from enum import Enum
import sys


class OperatingSystem(Enum):
    ARCH = "arch"
    UBUNTU = "ubuntu"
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


def read_person() -> Person:
    name = input("Name: ").strip()
    if not name:
        raise ValueError("Please enter a name.")
    try:
        age = int(input("Age: ").strip())
    except ValueError:
        raise ValueError("Please enter a whole number for age.") from None
    if age < 0:
        raise ValueError("Age must be zero or higher.")

    choices = ", ".join(system.value for system in OperatingSystem)
    # Convert the text here so the rest of the program uses known OS values.
    try:
        system = OperatingSystem(input(f"Preferred OS ({choices}): ").strip().lower())
    except ValueError:
        raise ValueError(f"Please choose an operating system from {choices}.") from None
    return Person(name, age, system)


def main() -> int:
    people = [
        Person("Imran", 22, OperatingSystem.UBUNTU),
        Person("Eliza", 34, OperatingSystem.ARCH),
    ]
    laptops = [
        Laptop(1, "Dell", "XPS", 13, OperatingSystem.ARCH),
        Laptop(2, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
        Laptop(3, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
        Laptop(4, "Apple", "macBook", 13, OperatingSystem.MACOS),
    ]
    try:
        people.append(read_person())
    except EOFError:
        print("Please enter a name, age, and operating system.", file=sys.stderr)
        return 1
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1

    availability = Counter(laptop.operating_system for laptop in laptops)
    most_available, best_count = availability.most_common(1)[0]
    for person in people:
        system = person.preferred_operating_system
        possible_laptops = find_possible_laptops(laptops, person)
        print(f"Possible laptops for {person.name}: {possible_laptops}")
        # Count the same laptops we just showed this person.
        count = len(possible_laptops)
        print(f"{person.name}: {count} available with {system.value}.")
        if best_count > count:
            print(f"You are more likely to get a laptop with {most_available.value}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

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
