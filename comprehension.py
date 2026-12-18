""" Comprehension 
1. What is comprohension & list comp
2. set and dictionary comp
"""

print("======== What is comprohension & list comprohension =====")
# Comprohension acts like spread operator!
""" Comprehension general syntax:
a) * iterable
b) <expression> for item in iterable. | new_list = [expression for item in iterable]
c) <expression> for item in iterable <condition> | new_list = [expression for item in iterable if condition]

Python'da Dictionary Comprehension sintaksisi:
new_dict = {key: value for item in iterable}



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


print("======= set and dictionary comp ===========")
numbs = [1, 5, 4, 20, 4, 5, 1, 4]
set_numbs = {*numbs}
print("set_numbs", set_numbs)

people = [("Robert", 20), ("Steve", 19), ("Joseph", 25)]
dict_people = {person[0]: person[1] for person in people}  # b version
print("dict_people", dict_people)

dict_people2 = {person[0]: person[1]
                for person in people if person[1] > 20}  # c version
print("dict_people2", dict_people2)
 