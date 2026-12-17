while True:
    username = input("Enter Username: ")
    if username =="Admin":
        print("Welcome To Home Page")
        break
    else:
        print("Incorrect Username, Please Try Again!")
'''
#Exercise 1


code = int(input("Enter Product's code :"))
name = input(" Enter Product's Name : ")
qty = int(input("Enter Quantity: "))
price= float(input("Enter Price: "))

total =qty*price
if total >=1 and total<=10:
    discount =10
elif total>10 and total<=20:
    discount = 20
elif total>20 and total<=30:
    discount = 30
elif total>30 and total<=40:
    discount = 40
elif total>40 and total<=50:
    discount = 50
elif total>50 and total<=60:
    discount = 60
else:
    discount =70

discount_price = total*(discount/100)
payment = total - discount_price

print("=========Reciept=========")
print(f"Product's Code : {code}")
print(f"Product name : {name}")
print(f"Quantity: {qty}")
print(f"Total Price : {total:.2f}$")
print(f"Discount: {discount}%")
print(f"Discount_Price: {discount_price}$")
print(f"Payment : {payment:.2f}$")


#Exercise 2
maths = float(input("Enter Your Maths Score :"))
physics = float(input("Enter Your Physics Score :"))
english = float(input("Enter Your English Score :"))
chemistry = float(input("Enter Your Chemistry Score :"))
history = float(input("Enter Your History Score :"))

total_score = maths+physics+english+chemistry+history
average= float(total_score/5)
if average >90 and average <=100:
    grade = "A"
elif average >80 and average <=90:
    grade = "B"
elif average >70 and average <=80:
    grade = "C"
elif average >60 and average <=70:
    grade = "D"
elif average >50 and average <=60:
    grade = "E"
else:
    grade = "F"


print("=========Your Grade=========")
print(f"Maths : {maths:.2f}")
print(f"Physics : {physics:.2f}")
print(f"English : {english:.2f}")
print(f"Chemistry : {chemistry:.2f}")
print(f"History : {history:.2f}")
print(f"Total Scores : {total_score:.2f}")
print(f"Average : {average:.2f}")
print(f"You Got Grade : {grade}")
print("______________Keep Fighting___________")

#Exercise 3
#A
n= int(input("Enter An Even Number (N) : "))
s=0
i=3
while i<= n:
    s=s+i
    i=i+2
    print(f"{i}+", end=" ")
print("Sum =", s)

#B
n= int(input("Enter An Odd Number (N) : "))
s=i+1
i=i+2
while i<= n:
    s=s+i
    i=i+2
    print(f"{i}+", end=" ")
print(" = ", s)
'''