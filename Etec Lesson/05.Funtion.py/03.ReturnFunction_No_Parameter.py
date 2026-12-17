'''
3. Return Funtion, With No Parameter
Syntax
def functionName():
    block of code
    return value
'''
#EX1
def rectangle():
    width = float(input("Enter Width : "))
    height = float(input("Enter height : "))
    area = width*height
    return area
print(f"Result = {rectangle()}")


#EX2
def square():
    angle = float(input("Enter Angle of Square : "))
    area= angle*angle
    return area
print(f"Result = {square()}")

#EX3
def triangle():
    bottom = float(input("Enter Bottom : "))
    height = float(input("Enter Height : "))
    area= (bottom*height)/2
    return area
print(f"Result = {triangle()}")

#EX4
def circle():
    r= float(input("Enter R : "))
    
    area= r*r*3.14
    return area
print(f"Result = {circle()}")    

#EX5
def eclipse():
    a = float(input("Enter A : "))
    b = float(input("Enter B : "))
    area= a*b*3.14
    return area
print(f"Result = {eclipse()}")   

#EX6
def trapezoid ():
    small_bottom = float(input("Enter Small Bottom : "))
    big_bottom = float(input("Enter Big Bottom : "))
    height= float(input("Enter Height : "))

    area = (small_bottom+big_bottom)*2/height
    return area
print(f"Result = {trapezoid()}")
