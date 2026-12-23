class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display_details(self):
        print("employee name is",self.name)
        print("employee salary is",self.salary)     
class Manager(Employee):
    def __init__(self, name, salary,number_of_employees):
        super().__init__(name,salary)
        self.number_of_employees = number_of_employees
    def display_manager_details(self):
        super().display_details()
        print("number of employees",self.number_of_employees)


        

hr1 = Manager("Ali",50000,5)

hr1.display_manager_details()
print(hr1.name)