class Employee:
    def __init__(self,name,department,salary):
        self.name= name
        self.department=department
        self.salary=salary
employee1= Employee("Ali","IT",3000)
print(getattr(employee1,"name"))
print(getattr(employee1,"salary"))
print(getattr(employee1,"department"))
setattr(employee1,"name","Abdiaziz")
print(getattr(employee1,"name"))
setattr(employee1,"age", 25)
print(employee1.age)
delattr(employee1,"salary")
print(getattr(employee1,"salary", "not available"))
print(hasattr(employee1,"salary"))