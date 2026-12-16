"""
Functions for the project.
1. Define vs Call
2. Parametr vs Argument
3. Keyword & default arguments
4. Scope of variables

"""

from unicodedata import name


print("=========== DEFINE vs CALL ===================")
# build in functions > print(), type(), input() bool() int() str()
# Function - reusable block of code that performs a specific task
# Instead of block {} in Java, Python uses indentation to define a block of code!

# Define build
def greet(a):
    print(f"How do you do, {a}")
# Call build
greet("John")  # Output: How do you do, John!



def greeting(b):
    print("greeting is executed")
    return f"Hello {b}!"

result1 = greet("John")
print("result1:", result1)  # Output: How do you do, John!

result2 = greeting("Bob")
print("result2:", result2)  # Output: Hello Bob!