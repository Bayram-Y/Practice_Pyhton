"""
LOOP OPERATORS
1.for
2.break/else
3.while
"""

print("============= Loop operators =============")
# Iterable objects > string, dict, tuple, list, range, map, filter

text = "MIT"
numbs = [10, 9, 5,7]
car_obj=dict(brand="Ferrari", year = 2026)
range_obj = range(5)

for letter in text:
    print(f"the letter: {letter}")

print("===========")

for number in numbs:
   print(f"the number: {number}")

for key in car_obj:
    print(f"the key: {key} => value: {car_obj.get(key)}")   

print("===========")
for x in range_obj:
    print(f"the element: {x}")

print("===========")
for x in range(1,20,5):
   print(f"the x: {x}")
      
print("============= break/ else =============")

for x in range(1,20,5):
   print(f"the x: {x}")
   if x > 100:
    print("Reached break")   
    break
else:
   print("Executed successfully")   

print("=========== while operator ==========")

numb = 40
while numb > 0:
   numb -= 10
   print(f"the numb equals {numb}")


print("========")   
count = 0
while True:
   count += 1
   x = int(input("Find number"))

   if x == 41:
        print(f"You found the number in {count} steps")
        break
   else:
      print("Wrong, please find again!")     
