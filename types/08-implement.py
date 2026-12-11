from datetime import date


class Person:
    def __init__(
        self, name: str, date_of_birth: date, preferred_car_brand: str
    ) -> None:
        self.name = name
        self.date_of_birth = date_of_birth
        self.preferred_car_brand = preferred_car_brand

    def is_adult(self) -> bool:
        return self.age >= 18

    @property
    def age(self) -> int:
        today = date.today()
        dob = self.date_of_birth
        return (
            # If the birthday hasn't occurred yet this year, subtract 1 from the year difference
            today.year
            - dob.year
            - ((today.month, today.day) < (dob.month, dob.day))
        )


def drivers_license_check(person: Person) -> str:
    if person.is_adult():
        return "Valid drivers license"

    return "This person is underage!"


imran = Person("Imran", date(2004, 12, 11), "Mercedes")
print(drivers_license_check(imran))  # should return 'Valid drivers license'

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
# I am getting an `AttributeError`: 'Person' object has no attribute 'age'.
# It is helpfull and I know exactly what to do:
# I need to change the instantiation of an object to have date of
# birth instead of age, and then I could make a dynamic property function
# which will allow me to calculate the age from the date_of_birth and
# today's date.
# Now update only the `is_adult` method to fix the error and check everything works correctly.
