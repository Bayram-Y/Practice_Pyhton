""" Packages & Debugging
1. Python Packages and Core Package
2. Package Manager & External Package
3. Debugging
Python: 1. Core package 2.External 3.File
"""

from PIL import Image
import turtle
print("======== Packages & Debugging ===========")


# t = turtle.Turtle()
# t.shape("turtle")
# t.speed(2)
# t.circle(150)
# turtle.done()


my_file = open("material/message.txt", "r")
try:
    content = my_file.read()
    print("content:", content)
finally:
    my_file.close()


# with
with open("material/message.txt", "r") as your_file:
    your_content = your_file.read()
    print("your_content:", your_content)


print(" Core package DONE")

print("======== Package Manager |External Packages ===========")
print("Package Manager - pip ")
# External Package > pypi.org. | pip3 list , pip3 --version
# Python > pip, pipenv
# Node.js > npm, yarn
# PHP  > Composer
# Macos >  Brew

# with Image.open("material/books.png") as img_obj:
#     resized_img = img_obj.resize((200, 200))
#     resized_img.show()
#     resized_img.save("material/sample.png")


print("======== Debugging ===========")


def get_summary(*args):  # def
    total_amount = 0
    for a in args:
        total_amount += a
        return total_amount  # solve the bug via debugging


test = 100
result = get_summary(1, 2, 3, 4, 5)  # call
print("result", result)
