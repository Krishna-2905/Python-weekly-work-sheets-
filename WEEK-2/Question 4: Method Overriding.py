class Animal:

    def sound(self):
        print("Animal Sound")


class Dog(Animal):

    def sound(self):
        print("Dog says Barks")


class Cat(Animal):

    def sound(self):
        print("Cat says Meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()