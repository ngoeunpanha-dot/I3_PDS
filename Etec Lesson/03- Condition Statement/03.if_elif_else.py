num1 = float(input("Enter First Number:"))
operator = input("Enter operator (+, -, *, /):")
num2 = float(input("Enter Second Number:"))

if operator == "+":
    print(f"{num1}+{num2}={num1+num2:.2f}")
elif operator == "-":
    print(f"{num1}-{num2}={num1-num2:.2f}")
elif operator == "*":
    print(f"{num1}*{num2}={num1*num2:.2f}")
elif operator == "/":
    print(f"{num1}/{num2}={num1/num2:.2f}")
else:
    print("Invalid Operater")

