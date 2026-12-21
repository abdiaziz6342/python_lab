class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display_details(self):
        print("Nmae: ",self.name) 
        print("Salary: ",self.salary)
    @staticmethod
    def is_invalid_salary(salary):
        if salary > 0:
            return True
        else:
            return False
employee1 = Employee("Bashir",50000)
# employee1.display_details() 
result = Employee.is_invalid_salary(-50000) 
print(result)


               
class Employee:
    company ="Garissa Water Agency"
    total_employees = 0
    def __init__(self,name,department,salary):
        self.name = name
        self.department = department
        self.__salary = salary
        Employee.total_employees += 1
    def display_details(self):
        print("Name: ",self.name)
        print("Salary: ",self.salary)
        print("department: ",self.department)
        print("company: ",self.company)
    @property
    def salary(self):
        return self.__salary
    # @salary.setter
    # def salary(self,new_salary):
    #     if new_salary > 0:
    #         self.__salary = new_salary
    #         print("salary updated successfully")
    #     else:
    #         print("invalid salary") 
    # @classmethod
    # def change_company(cls,new_company):
    #     cls.company = new_company           

employee2 = Employee("Qamar","HR",80000)  
employee3 = Employee("Qase","IT",80000)
employee2.display_details()
# employee2.salary = 60000
# employee2.change_company("garissa university")
employee2.display_details() 
print(employee3.name)
print(employee2.salary)

print(Employee.total_employees)             

               