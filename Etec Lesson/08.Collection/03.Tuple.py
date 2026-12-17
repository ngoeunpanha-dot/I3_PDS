fruit =("Apple", "Orange", "Banana")
print(fruit)
print(fruit[0])
print(fruit[1])


#can not Re-Asign value
# fruit['fruit'] = "Blubery"

#update
#if you want to update you need to convert to list
update_fruit = list(fruit)
update_fruit[0]="Blubery"
print(update_fruit)

print("--------------------------------------------")

num = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100,20,20)
for i in num:
    print(i)

print(num)

print(num.count(20))