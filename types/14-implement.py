from dataclasses import dataclass
from enum import Enum


class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"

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

people = [
    Person(name="Imran", age=22, preferred_operating_system=OperatingSystem.UBUNTU),
    Person(name="Eliza", age=34, preferred_operating_system=OperatingSystem.ARCH),
]

laptops = [
    Laptop(id=1, manufacturer="Dell", model="XPS", screen_size_in_inches=13, operating_system=OperatingSystem.ARCH),
    Laptop(id=2, manufacturer="Dell", model="XPS", screen_size_in_inches=15, operating_system=OperatingSystem.UBUNTU),
    Laptop(id=3, manufacturer="Dell", model="XPS", screen_size_in_inches=15, operating_system=OperatingSystem.UBUNTU),
    Laptop(id=4, manufacturer="Apple", model="macBook", screen_size_in_inches=13, operating_system=OperatingSystem.MACOS),
]

# new person

while True:
    name_input = input("Name: ").strip()

    if name_input:
        break

    print("Name cannot be empty.")

while True:
    age_input = input("Age: ")
    try:
        age_int = int(age_input)

        if age_int < 0:
            print("Age cannot be negative.")
            continue
        break
    
    except ValueError:
        print("Age must be a whole number.")

available_os = ", ".join(operating_system.value for operating_system in OperatingSystem)

while True:
    os_input = input(f"Preferred OS ({available_os}): ").strip().lower()

    for operating_system in OperatingSystem:
        if operating_system.value.lower() == os_input:
            preferred_os = operating_system
            break

    else:
        print("Invalid operating system.")
        continue

    break


new_person = Person(name=name_input, age=age_int, preferred_operating_system=preferred_os)

people.append(new_person)


for person in people:
    possible_laptops = find_possible_laptops(laptops, person)
    print(f"Possible laptops for {person.name}: {possible_laptops}")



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
