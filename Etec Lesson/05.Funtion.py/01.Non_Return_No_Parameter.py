# def greet ():
#     print("Hello Miss Universe, Hello Peurto Rico, Here. I am Than Rthna, Your Miss Universe")

# #call Function
# greet ()
# greet ()
# greet ()
# greet ()
# greet ()

#Ex1
def rectangle():
    width = float(input("Enter Width : "))
    height = float(input(" Enter Height : "))
    area = width*height
    print(f"Total Area is : {area:.2f}")

rectangle()
#EX2
def square():
    angle = float(input("Enter Angle of Square : "))
    area= angle*angle
    print("Total Area of The Square is : ", area)

square()
#EX3
def triangle():
    bottom = float(input("Enter Bottom : "))
    height = float(input("Enter Height : "))
    area= (bottom*height)/2
    print("Total Area of Triangle is : ", area)

triangle()
#EX4
def circle():
    r= float(input("Enter R : "))
    
    area= r*r*3.14
    print("Total Area of Circle is : ", area)

circle()

#EX5
def eclipse():
    a = float(input("Enter A : "))
    b = float(input("Enter B : "))
    area= a*b*3.14
    print("Total Area of Eclipse is : ", area)

eclipse()
#EX6
def trapezoid ():
    small_bottom = float(input("Enter Small Bottom : "))
    big_bottom = float(input("Enter Big Bottom : "))
    height= float(input("Enter Height : "))

    area = (small_bottom+big_bottom)*2/height
    print(f"Total Area Trapezoid : {area}")

trapezoid()



