class Animal:
    def speak(self):
        print("The animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print("The dog says Woof!")

class Cat(Animal):
    def speak(self):
        print("The cat says Meow!")

class Cow(Animal):
    def speak(self):
        print("The cow says Moo!")

animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.speak()