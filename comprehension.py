""" Comprehension 
1. What is comprohension & list comp
2. set and dictionary comp
"""

print("======== What is comprohension & list comprohension =====")
# Comprohension acts like spread operator!
""" Comprehension general syntax:
a) * iterable
b) <expression> for item in iterable
c) <expression> for item in iterable <condition>
"""

# list comp.
numbers = [1, 2, 3, 4, 5, 6, 20]
list_numbers = [*numbers]  # a version
list_numbers = numbers
print("list_number:", list_numbers)
print(numbers is list_numbers)
print(id(numbers), id(list_numbers))

people = [("Robert", 20), ("Steve", 19), ("Joseph", 25)]
list_people = [person[0] for person in people]  # b version
print("lsit_people", list_people)

cars = [
    ("Ferrari", 78),
    ("Toyota", 87),
    ("Audi", 116),
    ("BMW", 109),
    ("Pagani", 33),
]

# c version via condition = car[1] = 78,87,116
# list_cars = [car for car in cars if car[1] > 80]
list_cars = [car[0] for car in cars if car[1] > 80]
print("list_cars:", list_cars)
