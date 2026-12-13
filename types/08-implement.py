from datetime import date
class Person:
    def __init__(self, name: str, date_of_birth: date, preferred_car_brand: str):
        self.name = name
        self.date_of_birth = date_of_birth
        self.preferred_car_brand = preferred_car_brand
    def is_adult(self) -> bool:
      today = date.today()
      age = today.year - self.date_of_birth.year
      if (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day):
          age = age - 1
      return age >= 18

def drivers_license_check(person: Person):
  if person.is_adult():
    return 'Valid drivers license'

  return 'This person is underage!'

imran = Person("Imran", date(2004, 5, 1), "Mercedes")
print(drivers_license_check(imran)) # should return 'Valid drivers license'

# TASK 8:
#
# Add an `is_adult` method into the class, and make sure your code gives the expected output.
#
# Change the `Person` class to take a date of birth using
# the standard library's `datetime.date` class
# https://docs.python.org/3/library/datetime.html#datetime.date))
# and store the `date of birth` instead of `age`.
#
# Try to run your code now and observe how this change breaks your code.
# What kind of error do you get? Is it helpful in identifying where your next change needs to be?
#
# Now update only the `is_adult` method to fix the error and check everything works correctly.
# The error was AttributeError: 'Person' object has no attribute 'age'.
# It was helpful: mypy and Python both pointed to line 8, inside is_adult,
# so that was the only place to fix.