for i in range (40):
    print("Hello Python")



for i in range (50, 100, 5):
    print(i, end=" ")


for i in range (1000, 0, -100):
    print(i, end=" ")


#1+2+3+4+...+n= ?

n = int(input("Enter A Number : "))
total =0
for i in range(1, 1+n):
    total +=i
    print(f"{i}+", end=" ")
print("\b\b=", total)

#5!

n = int(input("Enter A Number : "))
total = 1
for i in range (1, n+1):
    total *=i
    print(f"{i}x",end=" " )
print ("\b\b=",  total)





