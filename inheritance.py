class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display_details(self):
        print("Name: ",self.name)
        print("Salary: ",self.salary)     
class Manager(Employee):
    pass
manager1 = Manager('Ali',550000)
manager2 = Manager('Abdi',60000)
manager1.display_details()


class Employee:
    def __init__(self,name,salary,department):
        self.name = name
        self.salary = salary
        self.department = department
    def dispaly_details(self):
        print("Name: ",self.name)
        print("Salary: ",self.salary)
        print("Department: ",self.department)
    def calculate_bonus(self):
        return int(self.salary * 0.10)
class HRManager(Employee):
    def recruit_employee(self):
        print("HR Manager is recruiting employees")  
employee1=Employee("Ali",30000,"Finance")  
hr1 = HRManager("Maryan",50000,"Human Resource") 
employee1.dispaly_details()
hr1.dispaly_details()
bonus =employee1.calculate_bonus()
print(f"Alis bounus is ",bonus)
print(type(bonus))
bonus = hr1.calculate_bonus()
print(f"maryan bounus is ",bonus)
hr1.recruit_employee()

# super()

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display_details(self):
            print("Name: ",self.name)
            print("Salary: ",self.salary)
class HRManager(Employee):
    def __init__(self,name,salary,employees_managed):
        super().__init__(name,salary)
        self.employees_managed = employees_managed
    def dispaly_manager_details(self):
        super().display_details()
        print("Employees managed: ", self.employees_managed)    

hr2 = Employee("Qassim",80000,)
hr1 = HRManager("Qase",70000,8)
hr2.display_details()
hr1.dispaly_manager_details()
        
        


        
