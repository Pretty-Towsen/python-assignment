#Number data
num = 30
price = 820.80
comp_num = 2 + 5j

print(type(num))
print(type(price))
print(type(comp_num))

#Text data
text = "python is one of the tech course"
text_num =50.80
text_2 = "I'm getting along in the python class"
text_3 = 'I like my dress'

print(type(text))
print(type(text_num))
print(type(text_2))
print(type(text_3))

#Boolean data
is_present = True
is_student = False

print(type(is_present))
print(type(is_student))

#collective data
lst = ['tangerine', 60, 0.05, 'yellow', False, 2 + 8j]

lst.append("mango")
lst.remove("tangerine")
lst.pop(4)

print(type(lst))
print(lst)

#tuple data
tup = (10,)
tup_2 = (10,"mango", 20, 50.88, "banana", True)

print(type(tup))
print(tup_2.count("mango"))
print(tup_2.index(50.88))
print(tup_2)

#set data
_set = {10, "mango", 20, 22.45, True," orange"}
print(type(_set))
_set.add("banana")
_set.remove(20)
print(_set)

#dictionay data
student_info = {
    "name": "Shola",
    "Age": 19,
    "height": 5.0,
    "gender": "female",
    "level":"100lv" 
}

print(type(student_info))
student_info.update (name = 'James')
student_info.update(department = "Computer Scince")
print(student_info.keys())
print(student_info.values())
print(student_info)

#None data
result = None

print(type(result))

result = 5 + 10

print(result)


#write a program that print numbers from 10 down to 1

num9 = 10
while num9 >= 1:
    print(num9)
    num9 -= 1

#use a whole loop to calculate and print the sum of the first 10 natural numbers 




#write a program that repeatedly prompt the users to enter a positive number,
#  the loop should only stop when the user enter the number greater than zero

for num1 in range(1, 21):
    if num1 % 3 == 0:
        continue
    print(num1)
