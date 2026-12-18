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
person_dic = dict(name="Marcus", age=35)  # via dict class
print(letters)

fruits = ['apple', 'banana', 'lemon', 'kiwi']
print("before fruits:", fruits)

fruits[2] = 'melon'
print("after fruits:", fruits)

# tuple
animal = ("dog", 'cat', 'fish', "lion")
tuple_obj = ("MIT", 7, True, None)

print(animal[0])
# animal[0] = "bird" # tuple never change

print("======= 2. Unpucking arguments ==========")

groups = ["MIT", "FLEXY", "DEVEX", "MG"]
(x, y, z, a) = groups  # we also remove () but not reccomend
(x, y, *z) = groups
print(f"the x: {x} and the y: {y}")
print("the z:", z)  # list

# *args > tuple


def calculate(*args):
    print("*args", args)
    total = 1
    for x in args:
        total *= x
    print(f"the total value: {total}")
    return total


# Call
calculate(1, 7, 2, 3)
print("============")
calculate(0, 2, 300)
print("============")
calculate(5, 7)

# **kwargs > dictionary


def introduce(**kwargs):
    print(f"the type (**kwargs) value: {type(kwargs)}")
    print(f"Hi, I am {kwargs["name"]} and I am {kwargs["age"]} years old")


# Call
introduce(name="Justin", age=25)
introduce(name="Shawn", age=27, single=True)
print("============")

#  print("Positional arguments:", args)
#   print("Keyword arguments:", kwargs)


def greeting(*args, **kwargs):
    print("*args >", args)
    print("**kwargs >", kwargs)


# call
greeting("hi", True, 10, name="John", age=22)

print("====== ZIP ======")

tuple1 = (1, 2, 3, 4)
tuple2 = ("a", "b", "c")

# Iterable objects: string, list, tuple, set, dictionary

zipped = zip(tuple1, tuple2)
print("zipped:", zipped)

result = list(zipped)
print(f"result: {result}")
