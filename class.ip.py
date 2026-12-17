"""
 Class deep diving
 1. Encapsulation 
 2. Inheritence
 3. Polimorphism
"""

print("============Inherintence============")
# Parent > Child
# Parent  provides only public and protected (state and method) to children


class Animal:  # Parent
 # state
    description = "The class is parent animals"

 # constuctor
    def __init__(self, voice):
        self._status = "animal is alive"
        self.voice = voice

     # method
    def make_voice(self):
        print(f"the animal can makes voice: {self.voice}")


class Dog(Animal):  # Child
    # state
    # constructor
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method

    def introduce(self):
        print(f"{self.name} says:  {self.sound} - {self.sound}")

    def protect(self):
        print("Yes, I can protect you!")

    def make_voice(self):
        print(f"the {self.name} says {self.sound}")


class Cat(Animal):  # Child
    # state
    # constructor
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method

    def introduce(self):
        print(f"{self.name} says:  {self.sound} - {self.sound}")

    def play(self):
        pass


class Fish(Animal):  # Child
    # state
    # constructor
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method

    def introduce(self):
        print(f"{self.name} says:  {self.sound} - {self.sound}")

    def swim(self):
        print("I can swim!")


dog = Dog("Rex", "wow", True)
cat = Cat("Tom", "Myow", True)
fish = Fish("Nemo", "ZzzZ", False)

dog.introduce()
dog.make_voice()
cat.introduce()
fish.introduce()

print("==========")
dog.make_voice()
cat.make_voice()
fish.make_voice()

print("==========")
print(Animal.description)
print(Dog.description)
print(dog.voice, fish.voice)
print("dog.status:", dog._status)
print("cat.status:", cat._status)


print("============ Polimorphism ============")
dog.make_voice()
fish.make_voice()

print("==========")
# fish object > Fish > Animal > Object Class
a = isinstance(fish, Fish)
b = isinstance(fish, Animal)
c = isinstance(fish, object)
result = a and b and c
print(f"the result:  {result}")

# fish  > Animal
data1 = issubclass(Fish, Animal)
data2 = issubclass( Animal, object)


print("data1, data2", data1,data2)
