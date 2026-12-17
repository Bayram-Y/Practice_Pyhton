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

print("=========== Special/magic methods ===================")
#Python's most common special methods include __init__, __str__, __len__, __getitem__, __setitem__, __delitem__, __iter__, __next__, __call__, and many more.


class Car():

    #state
    description = "This class makes cars"


    #constructor
    def __init__(self, name, year):
        self.name = name
        self.year = year    

    #method    
    def start_engine(self):
        print(f"The {self.name} engine has started.")

    def stop_engine(self):
        print(f"The {self.name} engine has stopped.")    


my_car = Car("Ferrari", 2025)   
my_car.start_engine()
my_car.stop_engine()    