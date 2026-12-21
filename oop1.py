class Employee:
    def __init__(self,name,age):
        self.name = name
        self._age = age
    def display_details(self):
            print("Name: ", self.name)    
            print("Age: ",self._age)
    def update_age(self,new_age):
         if new_age < 0:
              print("age cannot be negative")
         else:
              self._age = new_age  
employee1 = Employee("Ali",25) 

employee1.update_age(10)
employee1.display_details()                      