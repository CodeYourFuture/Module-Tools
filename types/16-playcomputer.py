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
#
# person1 is a Child. Child extends Parent, so it gets first_name, last_name
# and get_name() from Parent, plus its own previous_last_names list,
# change_last_name() and get_full_name().
#
# person1.get_name()      -> "Elizaveta Alekseeva" (inherited from Parent)
# person1.get_full_name() -> "Elizaveta Alekseeva" (no previous last names yet)
# person1.change_last_name("Tyurina") saves "Alekseeva" in previous_last_names
#                         and sets last_name to "Tyurina"
# person1.get_name()      -> "Elizaveta Tyurina"
# person1.get_full_name() -> "Elizaveta Tyurina (née Alekseeva)"
#
# person2 is a Parent. It only has get_name(). Inheritance goes from parent
# to child, not the other way, so the Child methods cause AttributeError.
person1 = Child("Elizaveta", "Alekseeva")
print(person1.get_name())
print(person1.get_full_name())
person1.change_last_name("Tyurina")
print(person1.get_name())
print(person1.get_full_name())

person2 = Parent("Elizaveta", "Alekseeva")
print(person2.get_name())
#print(person2.get_full_name()) # Error: Parent has no get_full_name method. Only Child has it.
#person2.change_last_name("Tyurina") # Error: Parent has no change_last_name method. Only Child has it.
print(person2.get_name())
#print(person2.get_full_name()) # Error: same reason, Parent has no get_full_name.
