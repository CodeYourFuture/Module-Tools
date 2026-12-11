# TASK 9
#
# Having done some research on encapsulation, think about the benefits.
#
# Think of some examples and in your own words write down some benefits and trade-offs of using encapsulation in classes:
# Benefits:
# 1. Encapsulation helps prevent other parts of the program from accidentally changing important data. For example, keeping a person's age private prevents other code from directly modifying it.
# 2. You can decide which information is accessible from outside the class. For example, you can allow other parts of the program to check whether someone is an adult without revealing their exact age.
# 3. You can change how a class works internally without affecting the rest of the program.
# 4. Other developers can use your class through its public methods without needing to understand how everything works internally.
# 5. By controlling how data is accessed and modified, you reduce the chances of accidental changes and unexpected behaviour.
# Trade-offs:
# 1. It requires more code, possible auxiliary methods, like getter or setter to access or modify private attributes.
# 2. It adds complexity to the overall class design, and can become harder to understand if there are many private attributes.
# 3. It makes the class a bit oppinionated (which is intentional), and less flexible.
# STRETCH TASK 9.1
#
# In the following  class, make the name property private
# Add a `get_name()` method to allow read-only access.


class Person:
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age

    # strech task:
    # def get_name(self):
    #     return self.__name

    # I preferred to use the decorator and return the value as property.
    # That way, I am hiding the implementation of the private attribute,
    # and adding only the getter as a property when it's called with `person.name`
    @property
    def name(self):
        return self.__name

    def is_adult(self):
        return self.__age >= 18


imran = Person("Imran", 22)
print(imran.name)
print(imran.age)  # fails
print(imran.__age)  # fails
print(imran.is_adult())  # works and prints True

eliza = Person("Eliza", 12)
print(eliza.name)
print(eliza.age)  # fails
print(imran.__age)  # fails
print(eliza.is_adult())  # works and prints False
