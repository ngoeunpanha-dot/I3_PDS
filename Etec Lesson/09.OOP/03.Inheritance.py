#parent Class
class Person:
    def __init__(self):
        self.name =""
        self.age = 0
        self.gender =""

#child class
#Single Inheritace
#Person->Student
class Student(Person):
    def __init__(self):
        super().__init__()
        self.id =''
        self.major =''

#Multiple Level Inheritance
#Person-->Student --> Teacher

class Teacher(Student):
    def __init__(self):
        pass

 
p= Person()
std= Student()
t = Teacher()

p.name = "Superman"
#print(p.name)


std.name= "Nha"
std.id ="S03998"
std.major = "Hacker"
# print(std.name)
# print(std.id)
# print(std.major)

t.id = "T939"
t.name = "Sophanin"
t.age = 23
t.gender = "Male"

print("----> Teacher Information<----")
print(f"id : {t.id}")
print(f"name : {t.name}")
print(f"age : {t.age}")
print(f"Gender : {t.gender}")