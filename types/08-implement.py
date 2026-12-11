from datetime import datetime


class Person:
    def __init__(
        self, name: str, date_of_birth: datetime | str, preferred_car_brand: str
    ):
        self.name = name
        self.date_of_birth = date_of_birth
        self.preferred_car_brand = preferred_car_brand

    # @property
    # def date_of_birth(self) -> datetime:
    #     return self._date_of_birth
    #
    # @date_of_birth.setter
    # def date_of_birtyh(self, value: dt.datetime | str):
    #     if isinstance(value, str):
    #         self._date_of_birth = datetime.fromisoformat(value)
    #     elif isinstance(value, datetime):
    #         self.__date_of_birth = value
    #     else:
    #         raise TypeError(
    #             "date_of_birth must be a datetime object or ISO format string."
    #         )

    def is_adult(self):
        return self.age >= 18

    @property
    def age(self):
        today = datetime.today().date()
        dob = datetime.fromisoformat(self.date_of_birth).date()
        return (
            # If the birthday hasn't occurred yet this year, subtract 1 from the year difference
            today.year
            - dob.year
            - (not ((today.month, today.day) >= (dob.month, dob.day)))
        )


def drivers_license_check(person: Person):
    if person.is_adult():
        return "Valid drivers license"

    return "This person is underage!"


imran = Person("Imran", "2004-12-11", "Mercedes")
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
