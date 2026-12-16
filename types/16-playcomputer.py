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

person1 = Child("Elizaveta", "Alekseeva")
# Creates a Child with an empty list of previous last names.

print(person1.get_name())
# Prints Elizaveta Alekseeva. Child gets this method from Parent.

print(person1.get_full_name())
# Prints Elizaveta Alekseeva because there are no previous last names yet.

person1.change_last_name("Tyurina")
# Saves Alekseeva in the list and changes the last name to Tyurina.

print(person1.get_name())
# Prints Elizaveta Tyurina using the current last name.

print(person1.get_full_name())
# Prints Elizaveta Tyurina (née Alekseeva) using the saved last name.

person2 = Parent("Elizaveta", "Alekseeva")
# Creates a new Parent with its own name.

print(person2.get_name())
# Prints Elizaveta Alekseeva.

# print(person2.get_full_name())
# Gives an AttributeError because get_full_name only exists in Child.

# person2.change_last_name("Tyurina")
# Gives an AttributeError because change_last_name only exists in Child.

print(person2.get_name())
# Still prints Elizaveta Alekseeva because the last name hasn't changed.

# print(person2.get_full_name())
# Gives the same AttributeError because Parent has no get_full_name method.