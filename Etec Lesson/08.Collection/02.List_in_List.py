students = [
    [1, "Panha", "Male", 10, "SE"],
    [2, "Phanin", "Male", 22, "Law"],
]

#How To Acess Value of list in list
print(students[0][1])
print(students[1][1])


# use loop to acess elementN of list in list
for row in students:
    for col in row:
        print(col, " ")
    print()










