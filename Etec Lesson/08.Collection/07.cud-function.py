students = []
def menu():
    print("----------->>Menu<<-----------")
    print("1. Create Student")
    print("2. Read Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

def create_student():
    print("----------->>Create Student<<-----------")
    id = int(input("Enter Student ID : "))
    name = input("Enter Student Name : ")
    age = int(input("Enter Student Age :"))
    gender = input("Enter Student Gender : ")
    mark = float(input("Enter Student Score : "))
    student = {
        "id": id,
        "name": name,
        "age": age,
        "gender": gender,
        "marks": mark
    }
    students.append(student)
    print("Create Student Successfully!")

def read_student():
        print("----------->>Read Student<<-----------")
        if not students:
            print("No Students Found.")
        else:
            for student in students:
                for v in student.values():
                    print(f"{v} | ", end="")
                print()
                print('-'*35)

def search():
    print("----------->>Search Student<<-----------")
    student_id = int(input("Enter Student ID To Search : "))
    #found = False
    for student in students:
        if student["id"]== student_id:
            print("Student Is Found")
            for key, value in student.items():
                print(f"{key} : {value}")
                #found = True
        else:
        #if not found:
            print("Student Is NOT Found")

def update():
    print("----------->>Update Student<<-----------")
    student_id = int(input("Enter Student ID To Search : "))
    for student in students:
        if student["id"] == student_id:
            print("Student Is Found, You Can Update The Information")
            new_name = input(f"Enter new name ({student['name']}): ")
            new_age = input(f"Enter new age ({student['age']}): ")
            new_gender = input(f"Enter new gender ({student['gender']}): ")
            new_marks = input(f"Enter new marks ({student['marks']}): ")

            student['name'] = new_name if new_name else student['name']
            student['age'] = int(new_age) if new_age else student['age']
            student['gender'] = new_gender if new_gender else student['gender']
            student['marks'] = float(new_marks) if new_marks else student['marks']
            print("Student's Information Was Updated ccessfully!")
            break
        else:
            print("Student Is NOT Found")
        #     found = True
        # if not found:
        #     print("Student Is NOT Found")

def delete():
    print("----------->>Delete Student<<-----------")
    student_id = int(input("Enter Student ID To Delete : "))
    for student in students:
        if student_id == student['id']:
            students.remove(student)
            print("Deleted Student Successfully!")
        else:
            print("Student is Not Found!")


#main
while True:
    menu()
    option = input("Enter your option: ")
    if option == "1":
        create_student()
    elif option == "2":
        read_student()
    elif option == "3":
        search()
    elif option == "4":
        update()
    elif option == "5":
        delete()
    elif option == "6":
        print("----------->>Exit<<-----------")
        break
    else:
        print("Invalid option. Please try again.")