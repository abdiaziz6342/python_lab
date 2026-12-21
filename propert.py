class Employee:
    def __init__(self,salary):
        self.__salary = salary
    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self,new_salary):
        if new_salary > 0:
            self.__salary = new_salary
            print("salary updated successfully")
        else:
           print("invalid salary") 
    @salary.deleter 
    def salary(self):
        print("salary cannot be deleted")          

employee1 = Employee(30000)
employee1.salary = 45000
employee1.salary = -5000
employee1.salary = 0
del employee1.salary

print(employee1.salary)

