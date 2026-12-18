"""
Tuple
1.What is tuple: tuple vs list
2. Unpucking arguments
3.zip
"""

# Java/PHP/Node.JS Array  => Python tuple

print("======= What is tuple: tuple vs list==========")

# literal.  # literallar orqali list payda qildiq 
numbs = [3, 5, 6, 7]
car_dic = {"brand": "Ferrari", "year": 1995}
print(numbs)

# constructor function # constructor  orqali list payda qildiq 
# List Pochtiy array uqsaydi, ogertiwge boladi!
# tuple Pochtiy array uqsaydi, ogertiwge bolmaydi!

letters = list("Hello World!")
person_dic = dict(name="Marcus", age=35) # via dict class
print(letters)

fruits = ['apple', 'banana', 'lemon', 'kiwi']
print("before fruits:", fruits)

fruits[2] = 'melon'
print("after fruits:", fruits)

# tuple
animal = ("dog", 'cat', 'fish', "lion")
tuple_obj= ("MIT", 7, True, None)

print(animal[0])
# animal[0] = "bird" # tuple never change