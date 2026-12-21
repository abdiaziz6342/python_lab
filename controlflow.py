status = "online"
if status == "online":
    print("the system is online")
else:
    print("the system is offline")  


def check_grade(marks):
    if marks >= 80:
        return "A"
    elif marks >=70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "D"
marks = int(input("Enter marks:"))
grade = check_grade(marks)
print(f"student with {marks} marks has attained grade {grade}")
try:
 num1 = int(input("Enter first number:"))
 num2 = int(input("Enter second number:"))
 operations = input("Enter an operation:(+,-,*,/)")
 if operations == "+":
    print("The result is ",num1 + num2)
 elif operations == "-":
    print("The result is: ",num1-num2)
   
 elif operations == "/":
    try:   
        print("The result is: ",num1/num2)
    except ZeroDivisionError:
        print(f"you cannot divided {num1} by {num2}")  
 elif operations == "*":
            print("The result is: ",num1*num2)
except ValueError:
    print("invalid input. Please enter a valid number.") 
age = 20
if age >= 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")       
age = int(input("Enter your age:"))
if age >= 18:
    print("you can vote")
else:
    if age <18:
        print("you cannot vote",18 - age,"more years!")   

marks = 75
grade = "A" if marks >= 80 else "B" if marks >= 70 else "C" if marks >= 60 else "D"
print(f"student with {marks} marks has attained grade {grade}")

age = int(input("Enter your age: "))
print(f"Age: {age}")
if age <= 12:
    print("Ticket:$5")
elif age >=12 and age <=17:
    print("Ticket:$8")
elif age >=18:
    print("Ticket:$12") 
         




