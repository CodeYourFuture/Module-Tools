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

person1 = Child("Elizaveta", "Alekseeva") # Creating object
print(person1.get_name()) # Prints name from Parent class
print(person1.get_full_name()) # Prints name from Child class
person1.change_last_name("Tyurina") # Changing last name
print(person1.get_name()) # Prints name again after changing
print(person1.get_full_name()) # Prints name including previous last name

person2 = Parent("Elizaveta", "Alekseeva") # Creating object
print(person2.get_name()) # Printing name from parent class
# print(person2.get_full_name()) # Error because no method in Parent class.
# person2.change_last_name("Tyurina") # Error because no method in Parent class.
print(person2.get_name()) # Prints name again
# print(person2.get_full_name()) # Error because no method in Parent class.
