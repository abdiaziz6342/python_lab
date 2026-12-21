print(type("Hello, World"))
print("My name is Abdiaziz")
print("I am learning Python")
print("lesson one")
employee_name = "Hassan"
employee_age = 25;
employee_salary = 35000.50;
is_employed = True;

print(type(employee_name))
print(type(employee_age))
print(type(employee_salary))
print(type(is_employed))



experience = 2
salary = 45000
has_degree = True;
if(experience >= 3 and salary < 40000) or has_degree:
    print("Eligible")
else: print("not eligible")


name = "Ali"
age =20

print(f"welcome {name}, you are {age} years old")
# name = input("Name:")
# city = input("City:")
# print(f"{name} lives in {city}")
score = 80
print("score:", score)


marks =[70,80,90]
print(sum(marks) / len(marks))

# num1 = int(input("enter first number:"))
# num2 = int(input("enter second number:"))
# sum_result=num1 + num2
# print(f"{sum_result}")


#list
students = ["Ali", "abdi", "alima"]
print(students)
students.append("musa")
students[0]="qase"
print(students[0])


#set does not support duplicates
unique_names = {"abdi", "ali", "amin", "abdi"}
print(unique_names)

#dictionary
book = {
    "name":"python",
    "price": 500,
    "aurthor":"abdi"
}
print(book)
print(book.get("name"))

budget = 200
rice =25
chicken= 40
bread = 8
milk = 6
total =rice+chicken+bread + milk
print(total)
change = budget - total
print(change)

my_balance = 320
fees = 50
month = my_balance // fees
print(f"month: {month}")
total_fees = month * fees
print(f"total:{total_fees}")
remaining = my_balance - total_fees
print(f"remaining:{remaining}")

#return value in python
def add_numbers(a,b):
    result = a+b
    return result
answer = add_numbers(20,30)
print(answer)



#difference between print and return





