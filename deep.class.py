# Paradigm > Functional Programming > Object-Oriented Programming > ...
# OOP 4 Concepts: Encapsulation, Abstraction, Inheritance, Polymorphism

print("=======Encapsulation =========")

"""
C++ Java > public private protected
PHP Typescript > public private protected 
Python > public __private, _protected

"""


class Account():
    # state
    description = "The class makes bank accounts"
    # constructor

    def __init__(self, owner, amount):
        self.__owner = owner
        self.__amount = amount

    # method
    def get_balance(self):
        print(f"the owner {self.__owner} has {self.__amount} usd")

    def deposit(self, amount):
        print("*deposit executed*", amount)
        self.__amount += amount

    def withdraw(self, amount):
        print("*withdraw executed*", amount)
        self.__amount -= amount

    @property
    def holder(self):
        return self.__owner

    @holder.setter
    def holder(self, new_owner):
        print("holder_setter", new_owner)
        self.__owner = new_owner
        

    def change_ownership(self, new_owner):
        print("change_ownership", new_owner)
        self.__owner = new_owner


my_account = Account("Marcus", 1000)
my_account.get_balance()

print("---------")
my_account.deposit(3500)
my_account.withdraw(400)
my_account.get_balance()

print("---------")
# my_account.amount= 10000000
# my_account.owner = "Bayram"
# my_account.get_balance()
print("---------")
# print(my_account.owner)

try:
    result = my_account.__amount
except Exception as err:
    print("No target state found", err)


# getter setter
print("owner before", my_account.holder) # state
# my_account.change_ownership("BAYYYYRAAAMMM")
my_account.holder = "BAYRAM"
print("owner after", my_account.holder)




