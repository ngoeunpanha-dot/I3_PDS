#EX1
import math
def square_area(n): #Defind function With 1 Parameter
    return n*n   
n= float(input("Ënter The n: "))
result = square_area(n)
print("\nSquare Area =", result)

#EX2
import math
def circle_area(r):
    return math.pi * r**2
r= float(input("Enter r : "))
result= circle_area(r)
print(f"\nCircle Area = {result}")

#EX3
import math
def rectangle_area(length, width):
    return length*width
l= float(input("Enter Length : "))
w= float(input("Enter Width : "))
result= rectangle_area(l, w)
print("\nRectangle Area = ",result)

#EX4
import math
def triangle_area(base, height):
    return (base*height)/2
b= float(input("Enter Base : "))
h= float(input("Enter Height : "))
result= rectangle_area(b, h)
print("\nTriangle Area = ",result)

#EX5
import math
def eclips_area(a, b):
    return math.pi*a*b
a= float(input("Enter A : "))
b= float(input("Enter B : "))
result= eclips_area(a, b)
print("\nEclips Area = ",result)

#EX6
import math
def trapezoid_area(a, b, h):
    return (a+b)*h/2
a= float(input("Enter Top Base : "))
b= float(input("Enter Bottom base : "))
h= float(input("Enter Height : "))
result= trapezoid_area(a, b, h)
print("\nTrapezoid Area = ",result)




