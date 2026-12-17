class Employee:
    def __init__(self, code=0, name="", sex="", salary=0):
        self.code= int(code)
        self.name= str(name)
        self.sex= str(sex)
        self.salary= float(salary)

    def input_data(self):
        print("=====Input Employee Information=====")
        self.code = int(input("Enter Employee Code : "))
        self.name = input("Enter Employee Name : ")
        self.sex = input("Enter Employee Sex : ")
        self.salary = float(input("Enter Employee Salary : "))

    def output_data(self):
        print("====Employee Information======")
        print(f"Code : {self.code}")
        print(f"Name : {self.name}")
        print(f"Sex : {self.sex}")
        print(f"Salary : {self.salary:,.2f}")

if __name__ == "__main__":
    e= Employee()
    e.input_data()
    e.output_data()



