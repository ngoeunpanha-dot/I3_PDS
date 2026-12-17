def CtoF():
    c= float(input("Enter Celsius : "))
    f= (c*9/5)+32
    print(f"{c}C = {f}F")
CtoF()

def FtoC():
    f= float(input("Enter Fahrenheit : "))
    c=(f-32)*5/9
    print(f"{f}F = {c}C")
FtoC()
