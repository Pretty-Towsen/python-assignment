#delare the following numeric data types and provide an example for each
#Numeric data types
num = 20
value = 108.55
comp_num = 3 + 8j

print(type(num))
print(type(value))
print(type(comp_num))

#write the python code snippet that perform arithmetric operators (addition,
#substraction,multiplication). Display the result of each.
#Arithmetric operators

num1 = 100.88
num2 = 80

total = num1 + num2
print("Addition of num1 + num2 is", total)

total = num1 - num2
print("subtraction of num1 - num2 is", total)

total = num1 * num2
print("multiplication of num1 * num2 is", total)

#Text data type
#declare a string and demostrate the following operators

surname = "Maxwell"
middle_name = " Titus"
full_name = surname + middle_name

print(surname)
print(middle_name)
print(full_name)

num1 = "22"
num2 = "10.50"

print(type(num1))
print(type(num2))

#Boolean data type
# Declare two boolean variables (True, False) and
#  demonstrate how to use them in a simple conditional statement

is_present = True
is_absent = False

print(type(is_present))
print(type(is_absent))

#sequential or Grouped data type
# Create and initialize the following sequential or grouped data types:

lst = ['Toyota', 20.50, 5,2 + 8j, 'orange', False]

lst.append("Gucci")
lst.pop(3)

print(type(lst))
print(lst)

#tuple data
tup = (10,)
tup_2 =(10,"white", 0.05, 22, "white", "green", False) 

print(type(tup))
print(tup_2.index(0.05))
print(tup_2.count("white"))
print(tup_2)

#set data
_set = {"blue","white", 11.80, 50, True}
print(type(_set))
_set.add("yellow") 
_set.remove("blue")
print(_set)

#Dictionary data type
# Create a dictionary with three key-value pairs. 
# Access and modify one of the values.

patient_info = {
    "name": "Ajibade",
    "weIght": "78kg",
    "purse": "98",
    "diagnosis": "maleria"
}

print(type(patient_info))
patient_info.update(name = 'Kolawole')
patient_info.update(blood_pressure = "130")

print(patient_info.keys())
print(patient_info.values())
print(patient_info)

#None data type
#Create a variable with a None value and demonstrate a simple check for None.

result = None

print(type(result))
result = 5 * 5
print(result)


#Write a Python code snippet that demonstrates the use of the following arithmetic operators

#Arithemetric operator
num1 = 45
num2 = 20

total = num1 + num2
print("Addition of num1 + num2 is", total)
  
total = num1 - num2
print("Subraction of num1 - num2 is", total)

total = num1 * num2
print("Multipication of num1 * num2 is", total)

total = num1 / num2
print("Division of num1 / num2 is", total)

total = num1 % num2
print("Modulus of num1 % num2 is", total)

total = num1 ** num2
print("Exponential of num1 ** num2 is", total)

#Comparison operators
#Write a Python program to demonstrate the use of comparison operators (==, !=, >, <, >=, <=) with examples.

print(num1 == num2)
print(num1 != num2)
print(num1 > num2)
print(num1 < num2)
print(num1 >= num2)
print(num1 <= num2)

#Logical operator
# Demonstrate the use of logical operators (and, or, not) in Python with simple boolean conditions

print('logical operator')
print(12 < 28) and (40 > 25)
print(-8 > -30) and (4 > 1)
print(-8 >= -15) or (60 < 40)
print(20 < 10) or (22 >= 10)
print(not (20 > 15))

#membership operator
#Use membership operators (in, not in) to check for the presence of an element in a list and a string.

toothpaste = ("colgate", "pepsodent", "maclean", "oralb", "close_up", "dabur")
print('colgate' in toothpaste)
print('colgate' not in toothpaste)

print('longrich' in toothpaste)
print('longrich' not in toothpaste)

print('pepsodent' in toothpaste)
print('pepsodent' not in toothpaste)

#repition
greet = "Hello world "
print(greet*3)


#dictionary data type
student_info = {
    "name":"Charles",
    "age": "20",
    "height": "5.0",
    "complexion": "dark_skin" 
}

print(type(student_info))
print(student_info["height"])

