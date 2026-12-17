from dataclasses import dataclass

@dataclass(frozen=True, eq=False)
class Person:
    name: str
    age: int
    preferred_car_brand: str

    def is_adult(self):
        return self.age >= 18

    def greet(self):
       return "Hello " + self.name + "!"

def drivers_license_check(person: Person):
  if person.is_adult():
    return 'Valid drivers license'

  return 'This person is underage!'

imran = Person("Imran", 22, "Mercedes")
imran2 = Person("Imran", 22, "Mercedes")
print(imran) # should print out all fields
print(drivers_license_check(imran)) # should return 'Valid drivers license'
print(imran.greet())

print(imran == imran2) 

# TASK 10.1:
# Convert the above `Person` class into a value type using `@dataclass`
# so you can print the class (and see it's type and properties)
# and compare class instances that are identical.
# Make sure your `is_adult` method and `drivers_license_check` free function both work.

# TASK 10.2:
# Make a new method on your Person class - `greet()` which should return `"Hello <person name>!"` when used.

# TASK 10.3:
# Read the @dataclass documentation here: https://docs.python.org/3/library/dataclasses.html

# Explain what `frozen=True` does to the class?
# frozen=True makes the instance of a class immutable. Once the instance has been created, its properties cannot be reassigned.

# What other options could you play around with and explore? Offer suggestions for any that would be useful here.
# @dataclass(eq=False)
#   this would give false when comparing 2 instances with identical properties
# 
# @dataclass(repr=False)
#   the default is repr=True, which creates a human readable representation of the object.
#   repr=False gives the default representation of the object (eg: <__main__.Person object at 0x7e7241ea29f0>), showing the module in which the class was defined, its name, indicates it's an object and the memory address it's allocated to.

