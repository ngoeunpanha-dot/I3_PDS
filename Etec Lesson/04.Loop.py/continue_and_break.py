#Break
for i in range (1,11):
    print(i, end=" ")
    if (i==5):
        break
#Continue
#skip 1 number
for i in range (1,11):
    if i==9:
        continue
    print(i, end=" ")

#for Skip 2 Numbers
for i in range (1,11):
    if i==9 or i==5:
        continue
    print(i, end=" ")

