
# defines what the Parent class contains: first name and last name
class Parent:
    def __init__(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name = last_name

# returns parent full name
    def get_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


# creates Child class that inherits attributes and methods from Parent
class Child(Parent):
    def __init__(self, first_name: str, last_name: str):
# calls the Parent constructor to initialise the inherited fields: first name and last name
        super().__init__(first_name, last_name)
# new list attribute only available on Child object
# type annotation error: we are not assigning a type of list to self.previous_last_name. To fix self.previous_last_names: list[str] = []
        self.previous_last_names = []

# new method that changes the Child last name
    def change_last_name(self, last_name) -> None:
# the previous last name is stored in a list
        self.previous_last_names.append(self.last_name)
# assigns new value to last name
        self.last_name = last_name

    def get_full_name(self) -> str:
# creates empty string
        suffix = ""
# if there is a previous last name,
        if len(self.previous_last_names) > 0:
# assigns new value to suffix
            suffix = f" (née {self.previous_last_names[0]})"
# returns first and last name and suffix
        return f"{self.first_name} {self.last_name}{suffix}"

# TASK 16:
# Play computer with this code
# Describe what is happening and why on each line below here
# If any lines cause errors, comment out the line and explain why the error happens


# Creates an instance of child
person1 = Child("Elizaveta", "Alekseeva")
# Prints: Elizaveta Alekseeva
print(person1.get_name())
# Prints: Elizaveta Alekseeva. There are no previous last names yet.
print(person1.get_full_name())

# stores the previous last name in the list and changes it to new value
person1.change_last_name("Tyurina")
# Prints: Elizaveta Tyurina
print(person1.get_name())
# Prints: Elizaveta Tyurina (née Alekseeva)
print(person1.get_full_name())

# Creates an instance of parent
person2 = Parent("Elizaveta", "Alekseeva")
# Prints: Elizaveta Alekseeva
print(person2.get_name())
# gives an attribute error: the class Parent doesn't have a get_full_name() method"
# print(person2.get_full_name())

# gives an attribute error: the class Parent doesn't have a change_last_name() method"
# person2.change_last_name("Tyurina")

# Prints: Elizaveta Alekseeva
print(person2.get_name())
# gives an attribute error: the class Parent doesn't have a get_full_name() method"
# print(person2.get_full_name())
