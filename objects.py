

import math


print("=========== Objects ===================")

# An object has state and methods properties. An object is an instance of a class.
# Everything in Python is an object.

print(type("Hello World"))  # <class 'str'>
print(type(10))  # <class 'int'>
print(type(True))  # <class 'bool'>

result = math.ceil(97.7)
print(result)  # 98

# Paradigm > Functional Programming > Object-Oriented Programming > ...
# OOP 4 Concepts: Encapsulation, Abstraction, Inheritance, Polymorphism

result = math.ceil(97.7)
print(result)  # 98

print("=========== Errors Handling ===================")
car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print("passed here")
    a = car_dict.speed  # this will raise an AttributeError because the attribute "speed" does not exist in the dictionary
    # this will raise a KeyError because the key "origin" does not exist in the dictionary
    result = car_dict["origin"]
    print("result:", result)
except Exception as err:
    print(f"General error occurred: {err}")
# except KeyError as err:
#     print(f"No origin state property found: {err}")
# except AttributeError as err:
#     print(f"AttributeError occurred: {err}")
else:
    print("Executed successfully without any errors")
finally:
    print("Final closing block")
