""" List
1. Working with list
2.List methods
3.Lambda function
4. enamurate, ma and filter
"""

print("========== Working with List ===============")
# Java/PHP/Node.JS Array  => Python list

# literal
person = {"name": "Justin", "age": 25}  # dictionary
people = ("Andrew", "Shawn", "John")  # tuple
groups = ["MIT", "FLEXY", "DEVEX", "MG"]  # list

for team in groups:
    print(f"the team: {team}")

# constructor
result = list("Hello World!")
print(f"the letters: {result} and size: {len(result)}")

print("----------------------------------")
fruits = ['apple', "orange", "lemon", "kiwi"]
a = fruits[0]
b = fruits[0:2]  # [0,1)
c = fruits[::3]
d = fruits[:: -1]  # reverse aqirinan basina qaray
print("a:", a)
print("b", b)
print("c", c)
print("d", d)

print("-----------List methods -----------------------")
# methods > append(), insert(), pop(), remove(), clear(), sort(), index() - mutable
letters = ["a", "b", "d"]
letters.append("c")  # add behind
print(f"the append letters result: {letters}")

letters.insert(0, "z")  # add front
print(f"the insert letters result: {letters}")

size = len(letters)-1
result = letters.pop(size)  # pop behind
print(f"the result pop: {result} and letters: {letters}")

result2 = letters.pop(0)  # pop front
print(f"the result2 pop: {result2} and letters: {letters}")


print("=======================")
animals = ["dog", "cat", "capybara", "fish", "lion"]
animals.remove("lion")
print(f"the result remove: {animals}")

del animals[2: 4]
print("animals delete", animals)

# if joq bolsa sol index, other language -1 result , in python value error
exist = animals.index("cat")
print("exist animals index:", exist)

animals.clear()
print("animals clear", animals)

if "cat" in animals:
    print(f"index of cat", animals.index("cat"))
else:
    print("cat does not exist")


print("=============================================")

numbers = [2, 20, 12, 8, 57]
numbers.sort()
print("sort default:", numbers)
numbers.sort(reverse=True)
print("sort reverse:", numbers)


# imutable sorted
numbs = [2, 20, 12, 100]
new_list = sorted(numbs)
print("numbs", numbs)
print("new_list result:", new_list)


# Lambda functions
print("================= Lambda functions ============================")
# lambda is small anonymous function!


def calculate(x, y): return x * y  # lambda anonymous function


result = calculate(3, 5)
print("result:", result)

people = [
    ("Robert", 20),
    ("Steve", 19),
    ("Joseph", 25),
    ("Michael", 37),
    ("Ali", 40)

]

# sort by alphabet in result1 via lambda
people.sort()
print("people(1)", people)

# sort by age via lambda
people.sort(key=lambda person: person[1])
print("people(2) via age", people)

