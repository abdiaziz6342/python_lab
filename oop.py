class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
employee1 = Employee("Ali",50000)
employee2 = Employee("Abdiaziz",50000)
employee1.name = "bashir"
print(employee1.name)
print(employee2.name)

class student:
    def __init__(self,name,course):
        self.name = name
        self.course = course
    def display_details(self):
        print("Student Name: ", self.name)
        print("Course: ", self.course)    
student1 = student("Nuria", "Human Resorce")
student2 = student("Adan", "Software") 
print(student1.name,student1.course)
print(student2.name,student2.course) 
student1.display_details() 
student2.display_details()

# instance attribute and class attribute
class Employee:
    #class attribute = shared by all objects
    company = "Garissa Tech Solution"
    def __init__(self,name,salary):
        # instance attribute = belongs to individual objects
        self.name = name
        self.salary = salary
employee1 = Employee("Hassan",30000)
employee2 = Employee("Amina",45000)
print(employee1.name)
print(employee1.salary)
print(employee1.company)
print(employee2.name)
print(employee1.salary)
print(employee2.company)

# Encapsulation
# class Employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.__salary = salary
#     def display_salary(self):
#         print("Salary: ", self.__salary)
# employee4 = Employee("Qase",30000)
# print(employee4.name)
# print(employee4._Employee__salary)


class Employee:

    def __init__(self, name, department, salary):

        # Public attribute
        self.name = name

        # Protected attribute
        self._department = department

        # Private attribute
        self.__salary = salary

    def display_details(self):
        print("Name:", self.name)
        print("Department:", self._department)
        print("Salary:", self.__salary)


employee1 = Employee("Ali", "HR", 90000)

# Accessing public attribute
print(employee1.name)

# Accessing protected attribute
print(employee1._department)


# Accessing private attribute through a method
employee1.display_details()




  


        