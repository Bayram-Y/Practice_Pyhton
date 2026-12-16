"""
Functions for the project.
1. Define vs Call
2. Parametr vs Argument
3. Keyword & default arguments
4. Scope of variables

"""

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

print("=========== KEYWORD vs DEFAULT ARGUMENTs ===================")
#Define 

def give_great(name, age): #age=28): #age=28 is a default argument
    print("give_great is executed")
    return f"Hi {name}, you are {age} years old!"

#call
result3 = give_great("Marcus", age=28)  # Output: Hi Marcus, you are 28 years old! and age is a keyword argument
print("result3:", result3)

print("=========== SCOPE of VARIABLES ===================")
# Scope of variables: Local vs Global

b = 100 

def calculate(a, b): #2
    c = a * b #1
    print(f"#the c value: = {c}")

    #call
calculate(5, 50)  