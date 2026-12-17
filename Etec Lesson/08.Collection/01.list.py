# variableName = [val1, val2,...]
# index: 0 -> n-1
'''
student = [1, "superman", "Male", "SE", 4.0, True]
# how to access element of array

print(student[0])
print(student[1])
print("-----------")

# use loop to access element of list
for i in range(len(student)):
    print(student[i])


# for std in student:
#     print(std)
'''


num= [10, 20, 30, 40, 50, 60]
for n in num:
    print(n, end=' ')
print(num)

#Update value of List
num[1]= 1000
print(num)


#append()

num.append(300)
num.append(300)
print(num)

# Extend
num.extend([1000,400,600])
print(num)

#insert()

num.insert(0, 40000)
print(num)

#Len()
print(len(num))



#pop()
num.pop()
print(num)

num.pop(3)
print(num)

num.pop(2)
print(num)


#remove()

num.remove(1000)
print(num)


#sort()

num2 = [10,30,56,36,90,60]
print(num)


num2.sort()
print(num2)


alphabets = ['A', 'C', 'B', 'E', 'F', 'H', 'G']
print(alphabets)


alphabets.sort()
print(alphabets)


print(alphabets.index('F'))


#clear()
alphabets.clear()
print(alphabets)







































































































