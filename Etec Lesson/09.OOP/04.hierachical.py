class Animal:
    def walk(self):
        print("It is walking")

class Cat(Animal):
    pass

class Dog(Animal):
    pass

a= Animal()
c=Cat()
d=Dog()

a.walk()
c.walk()
d.walk()

