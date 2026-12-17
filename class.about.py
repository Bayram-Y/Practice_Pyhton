"""
About Class
Ordinary vs static properties
special methods
"""

print("=========== Class ===================")
# Class - A class is a blueprint for creating objects. It defines a set of attributes and methods that the created objects will have.
# structure > state constructors > methods > properties


class Person:
    # state
    message = "class state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # methods
    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

    @classmethod
    def explain(cls):
        print("Static method property executed! This is a class method!")


person1 = Person("Marcus", 28)
person2 = Person("Justin", 25)
person3 = Person("Alice", 30)


# ordinary vs static properties
print("person1.name:", person1.name)

# ordinary methods 
person1.introduce()
person2.introduce()


print("=========== Ordinary vs static properties ===================")
# static state 
new_message = Person.message
print("new_message:", new_message)


# static methods
Person.explain()