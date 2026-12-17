'''
-Parent Class, Super Class, base class
-Child Class, Sub Class, Derived Class
===================
type of inheritance in python:
1.single inheritance: father->child
2.multiple level inheritance : Grandfather->father->child->grandchild
3.Hierichical inheritance: father->child1, father->child2, father->child3, ...
4.Multiple inheritance : In Python Not With this Type of Inheritance
'''
'''
class Person:
    #default constructor
     def __init__(self):

        self.name ='Null'
        self.age =0
        self.gender = 'Null'




    # name= ''
    # age= 0
    # gender= ''

p1 = Person()
p2 = Person()
p3 = Person()
p4 = Person()

# p1.name ="Nha"
# p2.name ="Nin"
# p3.name ="Panha"
# p4.name ="Sophanin"

print(p1.name)
print(p2.name)
print(p3.name)
print(p4.name)
'''
class Person:
    #constructor with parameter
     def __init__(self, n, a, g):

        self.name =n
        self.age =a
        self.gender =g

#How to Craete Object When Constructor With Parameter

p1 = Person("Nha", 20, "Male")
p2 = Person("Nin", 23, "Male")
p3 = Person("Sophanin", 23, "Male")
p4 = Person("Panha", 20, "Male")


print(p1.name)
print(p2.name)
print(p3.name)
print(p4.name)


