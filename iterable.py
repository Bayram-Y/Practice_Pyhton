print(" Iterable Objects & Range")
# Iterable objects: string, list, tuple, set, dictionary

range_obj = range(3) # [0, 3)
print(f"range_obj: {range_obj}")

text = "MIT"
for letter in text:
    print(f"letter: {letter}")

for element in range_obj:
    print(f"element: {element}")    


print(" ======Dictionary ======")
# dictionary is JSON object 
person = {
    "name": "Marcus",
    "age": 28,
    "single": True
}

person_obj = dict(name="Marcus", age=28, single=True) # the best way to create a dictionary is using dict() function

print(f"person: {person}")
print(f"person_obj: {person_obj}")

name = person_obj["name"]
hobby = person_obj.get("hobby") 
print(f"name: {name}, hobby: {hobby}") # hobby is None because it does not exist in the dictionary
balance = person_obj.get("balance", 0) # if balance does not exist, return 0
print(f"name: {name}, hobby: {hobby} balance: {balance}")

for key in person_obj:
    print(f"the value: {person_obj[key]}") # this is the best way to get the value of a key in a dictionary
    print(f"the key: {key}, value: {person_obj[key]}")


print(" ======Errors handling ======")

car_dict = dict(name="Toyota", year=2026, electric=True) 



result = car_dict["origin"] # this will raise a KeyError because the key "origin" does not exist in the dictionary
print(f"result: {result}")
