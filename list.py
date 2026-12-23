# fruits = ['banana', 'orange', 'mango', 'lemon','mango','mango','mango'] 
# print(len(fruits))
# fruits.append('apple')
# fruits.insert(1,'grapes')
# fruits.sort()
# fruits.extend(['kiwi','pear'])
# # fruits.reverse()
# fruits.remove('banana')
# fruits.pop(1)
# print(fruits.count('mango'))

# print(fruits)
students = ["Ali","Ahmed","Maryan","Hassan"]
students[1]="Qase"
print(students[0])
print(students[1])
print(students[2])
print(students[3])


# append() = adds one item at the end of a list

# simple
students.append("Bashir")
print(students)

# real_world
new_student = "Halima"
students.append(new_student)
print(students)

# Advanced
scores = [75,80,65,90]
new_score = 95
if new_score >= 0 and new_score <= 100:
    scores.append(new_score)
print(scores)    

# insert = adds an item at a specific position in alist

# simple
numbers =[10,20,40]
numbers.insert(2,30)
print(numbers)

# real-world
employees = ["Ali","Ahmed","Hassan"]
employees.insert(0,"Abdiaziz")
print(employees)

# advanced
employees = ["Ali","Ahmed","Maryan","Hassan"]
missing_employee = "Abdiaziz"
position = 2
employees.insert(position,missing_employee)
print(employees)

# extend = adds multiple items from another iterable to the end of a list
# simple
numbers = [1,2,3]
numbers.extend([4,5])
print(numbers)

#real world = combining employee records
department_a = ["Ali","Ahmed"]
department_b = ["Abu","Issa"]
department_a.extend(department_b)
print(department_a)

# advanced = combining recruitment batches
batch_one =  ["Ali","Ahmed","maryan"]
batch_two =  ["Hassan","Amin","Fatuma"]
batch_three =  ["Bishara","Halwa","Suada"]
all_recruitment= []
all_recruitment.extend(batch_one)
all_recruitment.extend(batch_two)
all_recruitment.extend(batch_three)
print(all_recruitment)

# remove = removes the first occurence of a specified value
# simple
numbers =[10,20,40,50]
numbers.remove(50)
print(numbers)

# real world = removing a withdrawn student
students = ["Ali","Ahmed","Maryan","Hassan"]
withdrawn_student = "Ahmed"
if withdrawn_student in students:
    students.remove(withdrawn_student)
print(students)   

# advanced = Removing all duplicate values
employees = ["Ali","Ahmed","Maryan","Ali", "Hassan"]
while "Ali" in employees:
    employees.remove("Ali")
print(employees)    




