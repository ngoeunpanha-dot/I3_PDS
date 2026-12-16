#input(), int(), float(), str()
#input student Information
id= input("Enter Your ID: ")
name=input("Enter Your Name: ")
age=  int(input("Enter Your Age: "))
score= int(input("Enter Your Score: "))
gpa= float(input("Enter Your GPA: "))

#Display Student Information
print("_________<<Student Information>>_____________")
print("ID: ",id)
print("Name: ",name)
print("Age: ", age)
print("Score:", score)
print("GPA: ", gpa)
# name="sok dara"
# age=25
# major="Data Science"
# GPA=3.9
# print("====================================================")
# print("Name. :", name)
# print("Age.  :", age)
# print("Major :", major)
# print(f"GPA   :{GPA:.2f}")


# """(b) Below the card, print every value followed by the name of its type, using type(value).__name__."""
# print("====================================================")
# print(name,"->",type(name))
# print(age,"->",type(age))
# print(major,"->",type(major))
# print(GPA,"->",type(GPA))