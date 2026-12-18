"""Array & Set
 1.Array
 2. Set
 3. Specific operators with set
"""
# Java/PHP/Node.JS Array  => Python list
from array import array
print("============ Array =========")

numbers = array("i", [1, 4, 5, 6, 7, 8])
print("numbers(1):", numbers)

numbers.append(100)
numbers.insert(0, 14)
print("numbers(2):", numbers)

numbers.remove(5)
numbers.pop()
print("numbers(3):", numbers)

del numbers[0:2]
print("numbers(4):", numbers)

print("========== Set ===========")
# Set of unique collection without keeping order!
new_numbers = array("i", [1, 4, 5, 7, 4, 6, 7, 4, 8])
numbs_set = set(new_numbers)
print(f" the numbs_set: {numbs_set}  and type  {type(numbs_set)}")

numbs_set.add(200)
print(f" the numbs_set(1): {numbs_set}  and type  {type(numbs_set)}")

numbs_set.add(7)
print(f" the numbs_set(2): {numbs_set}  and type  {type(numbs_set)}")

print("============= Specific operators  ===============")
#  | & - ^

a = {10, 20, 50}
b = {20, 40}

result1 = a | b  # union
result2 = a & b  # and
result3 = a - b  # difference
result4 = a ^ b  # simmetric difference



print(f" the union result(1) {result1}")
print(f" the and result(2) {result2}")
print(f" the difference result(3) {result3}")
print(f" the simmetric result(4) {result4}")


