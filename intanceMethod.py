# class Employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary
    # def dispaly_details(self):
    #     print("Name: ",self.name)
    #     print("Salary: ",self.salary)

# employee1 = Employee("Mohamed",100000)
# employee2 = Employee("Ibrahim",900000) 
# employee1.dispaly_details()
# Employee.dispaly_details(employee2)         
# instance method can change attributes
class Employee:
    def __init__(self,name,department,salary):
        self.name = name
        self.salary = salary
        self.department = department

    def dispaly_details(self):
            print("Name: ",self.name)
            print("Salary: ",self.salary)
            print("department: ",self.department)

    def increase_salary(self,amount):
            self.salary += amount
            print("New salary: ",self.salary)    

    def change_department(self,new_department):
        self.department = new_department
        print("New Department: ",self.department)

employee1 = Employee("Ahmed","HR",300000)
employee2 = Employee("Maryan","Finance",400000)

employee1.dispaly_details()
print("____________________")
employee2.dispaly_details()
print("____________________")
employee1.increase_salary(5000)
print("____________________")
employee2.change_department("IT")
print("____________________")
employee1.dispaly_details()
print("____________________")
Employee.dispaly_details(employee2)



