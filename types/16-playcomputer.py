class Parent:
    def __init__(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name = last_name

    def get_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


class Child(Parent):
    def __init__(self, first_name: str, last_name: str):
        super().__init__(first_name, last_name)
        self.previous_last_names = []

    def change_last_name(self, last_name) -> None:
        self.previous_last_names.append(self.last_name)
        self.last_name = last_name

    def get_full_name(self) -> str:
        suffix = ""
        if len(self.previous_last_names) > 0:
            suffix = f" (née {self.previous_last_names[0]})"
        return f"{self.first_name} {self.last_name}{suffix}"


# TASK 16:
# Play computer with this code
# Describe what is happening and why on each line below here
# If any lines cause errors, comment out the line and explain why the error happens

person1 = Child(
    "Elizaveta", "Alekseeva"
)  # Creates a Child instance. It inherits attributes and methods from Parent.
print(
    person1.get_name()
)  # Calls the inherited Parent method. Output: Elizaveta Alekseeva
print(
    person1.get_full_name()
)  # Calls the Child method. No previous last names exist yet. Output: Elizaveta Alekseeva
person1.change_last_name(
    "Tyurina"
)  # Saves Alekseeva in previous_last_names and changes the last name to Tyurina.
print(
    person1.get_name()
)  # Calls the inherited Parent method using the updated last name. Output: Elizaveta Tyurina
print(
    person1.get_full_name()
)  # Calls the Child method and includes the previous last name. Output: Elizaveta Tyurina (née Alekseeva)
person2 = Parent("Elizaveta", "Alekseeva")  # Creates a Parent instance.
print(
    person2.get_name()
)  # Calls the get_name() method, defined in Parent. Output: Elizaveta Alekseeva
# print(person2.get_full_name())  # AttributeError: Parent does not have a get_full_name() method. This method is only defined in Child.
# person2.change_last_name("Tyurina") # AttributeError: Parent does not have a change_last_name() method. This method is only defined in Child.
print(
    person2.get_name()
)  # Calls the get_name() method, defined in Parent. Output: Elizaveta Alekseeva
# print(person2.get_full_name())  # AttributeError: Parent does not have a get_full_name() method.
