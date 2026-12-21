i = 1
while i <= 10:
    print(i)
    i += 1
j = 10
while j >= 1:
    print(j)
    j  -= 1  

# number = int(input("Enter a number: ")) 
# multiply_by = 1
# while multiply_by <= 10:
#     product = number * multiply_by
#     print(f"{number} * {multiply_by} = {product}")
#     multiply_by += 1 

numbers = [1,2,3,4,]
squred_numbers = [] 
for number in numbers:
    result = number ** 2
    squred_numbers.append(result)  
print(squred_numbers)

#list comprehention  
squred_numbers = [number ** 2 for number in numbers]
print(squred_numbers) 
students = ["Ali","Ahmed","Aisha"]    
webmail = [student + "@gmail.com" for student in students] 
print(webmail)

