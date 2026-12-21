class Employee:
    company= "ABC"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
employee1 = Employee("Ali",30000) 
employee2 = Employee("Abdi",30000)
Employee.change_company("XYZ")
print(employee1.company) 
print(employee2.company)           