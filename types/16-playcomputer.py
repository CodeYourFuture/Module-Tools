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

person1 = Child("Elizaveta", "Alekseeva")  # Child starts with an empty name history.
print(person1.get_name())  # Elizaveta Alekseeva, using the method from Parent.
print(person1.get_full_name())  # Elizaveta Alekseeva, with no earlier surname to add.
person1.change_last_name("Tyurina")  # This saves Alekseeva before changing the surname.
print(person1.get_name())  # Elizaveta Tyurina, using the current surname.
print(person1.get_full_name())  # Elizaveta Tyurina (née Alekseeva), using the history.

person2 = Parent("Elizaveta", "Alekseeva")  # Parent stores the two names.
print(person2.get_name())  # Elizaveta Alekseeva.
# print(person2.get_full_name())  # AttributeError because only Child has this method.
# person2.change_last_name("Tyurina")  # AttributeError for the same reason.
print(person2.get_name())  # Elizaveta Alekseeva because the surname never changed.
# print(person2.get_full_name())  # Parent still has no get_full_name method.
