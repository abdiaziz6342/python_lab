#lesson 1
#what is a function
#defining function
#calling function
#practical example

#withouth function
monthly_salary=2500
annual_salary=monthly_salary*12
print(annual_salary)
monthly_salary=1000
annual_salary=monthly_salary*12
print(annual_salary)

#with function
def calculate_salary(monthly_salary):
    annual_salary=monthly_salary*12
    print(annual_salary)
calculate_salary(1000) 
calculate_salary(4000) 


#lesson 2
# paramaters and arguments
# parameter = is a variable inside the function definition
# argument = the actual value passed when calling the function 

def greet_student(name):
    print("welcome",name) 
greet_student("Ali")
greet_student("Abdi")


#positional argument = are arguments passed according to their position
# def student_info(name,course):
#     print("Name:",name)
#     print("course:",course)
# student_info("Abdiaziz","software Engineering") 

#practical project=employee salary calculator
def employee_salary(name,monthly_salary):
    annual_salary=monthly_salary*12
    print("------------------------")
    print("employee salary".upper())
    print("------------------------")
    print("Name:",name)
    print("Monthly_salary:",monthly_salary)
    print("Annual_salary:",annual_salary)
employee_salary("Musa",50000)  
employee_salary("Awale",60000) 



#lesson3 return values in python
#a return value is information that a function sends back to the place where it was called
#example
# def add_numbers(a,b):
#     result = a + b
#     return result
# answer = add_numbers(20,30)
# print(answer)

#difference between print and return = print displays information while retun sends information back
#A using print()
# def calculate_salary(monthly_salary):
#     annual_salary=monthly_salary*12
#     print(annual_salary)
# result = calculate_salary(2000)
# print(result)


# #B using return()
# def calculate_salary(monthly_salary):
#     annual_salary=monthly_salary*12
#     return annual_salary
    
# result = calculate_salary(2500)
# print(result)

#practical project

# def calculate_annual_salary(monthly_salary):
#     annual_salary = monthly_salary*12
#     return annual_salary 
# ali_salary = calculate_annual_salary(40000)
# ahmed_salary = calculate_annual_salary(5000)
# print("Ali's annual salary:", ali_salary)
# print("Aahmed's annual salary:", ahmed_salary)
# total_salary = ali_salary + ahmed_salary
# print("Total annual payroll:", total_salary)
def calculate_salary(monthly_salary):
    annual_salary=monthly_salary*12
    print (annual_salary)
ali_salary=calculate_salary(10000)
abdi_salary=calculate_salary(20000)
print(ali_salary)
print(abdi_salary)


def add_numbers(a,b):
    result = a + b
    print("inside function:",result)
answer = add_numbers(10,20)
print("outside function:",answer)