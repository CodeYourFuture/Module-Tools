from dataclasses import dataclass

@dataclass
class Person:
    name: str
    age: int
    preferred_car_brand: str

    def is_adult(self):
        return self.age >= 18

    def greet(self) -> str:
        return f"Hello {self.name}!"

def drivers_license_check(person: Person):
  if person.is_adult():
    return 'Valid drivers license'

  return 'This person is underage!'

imran = Person("Imran", 22, "Mercedes")
print(imran) # should print out all fields
print(drivers_license_check(imran)) # should return 'Valid drivers license'


# TASK 10.1:
# Convert the above `Person` class into a value type using `@dataclass`
# so you can print the class (and see it's type and properties)
# and compare class instances that are identical.
# Make sure your `is_adult` method and `drivers_license_check` free function both work.

another_imran = Person("Imran", 22, "Mercedes")
print(imran == another_imran) # prints True because all the fields match

# TASK 10.2:
# Make a new method on your Person class - `greet()` which should return `"Hello <person name>!"` when used.

print(imran.greet()) # prints Hello Imran!

# TASK 10.3:
# Read the @dataclass documentation here: https://docs.python.org/3/library/dataclasses.html
# Explain what `frozen=True` does to the class?
# What other options could you play around with and explore? Offer suggestions for any that would be useful here.

# frozen=True makes the fields read-only after I create a Person.
# If I try to assign a new age, Python raises a FrozenInstanceError.

# I could try kw_only=True so I have to write the field names when I create a Person. That makes it clear what each value is for.
# I could also try order=True to sort people by name, since name is the first field in this class.