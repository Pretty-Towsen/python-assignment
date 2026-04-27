#Bitwise Operators
 #Write a Python code snippet to demonstrate the use of bitwise operators (&, |, ^, ~, <<, >>) on integers.
print(10 & 4)
print(5 | 2)
print(8 ^ 4)
print(~5)
print(7 << 2)
print(6 >> 2)

#Ternary Operators
 #Write a Python expression that uses a ternary operator to assign a value based on a condition.
price = 600
price_condition = "good" if price  >= 600 else "bad"
print(price_condition)

price_condition2 = "good" if price < 600 else "bad"
print(price_condition2) 

#Assignment Operators
#Demonstrate the use of assignment operators (=, +=, -=, *=, /=, %=, **=) with examples.
a = 8
b = 3

a += b
print(a)

a -= b
print(a)

a *= b
print(a)

a /= b
print(a)

a %= b
print(a)

a //= b
print(a)

a **= b
print(a)

# Declaring and Naming Variables
#How do you declare a variable in Python? Provide an example.

#variables can be declared by the addition of assigning symbol. variables are containers used in storing values or data.

patient_name = "Adegoke" 
blood_pressure = 98
height = 6.0
comp_num = 6 + 5j

print(type(patient_name))    
print(type(blood_pressure))
print(type(height))
print(type(comp_num))

#What are the rules for naming variables in Python? Provide examples of valid and invalid variable names.

#they are as follows: using of underscore to join two words
#using of equal to sign or assign symbol 
#you can use lowercase for the first word and uppercase for the second without putting an hyphen
#you can use underscore to start a variable.

#examples of valid variable names are as follows;
#name = "Lukman"
#age = 30
#height = 5.0
#_score = 75

#invalid variable names are; price-condition, 2score, 
#don't use hyphen to join two words together, English-score
#dont use figure to start the name of your variables, 33cl = 
#don't use python keywords such as if, else or return.

# Declare and assign the following variables:
 # i) A string variable named greeting with the value "Hello, World!"
#  ii) An integer variable named age with the value 25
 # iii) A float variable named height with the value 5.8
 # iv) A boolean variable named is_student with the value True

 
greeting = "Hello World!" 
age = 25
height = 5.8
is_student = True 

print(greeting)
print(age)
print(height)
print(is_student)


#String Indexing and Slicing
# a) Given the string message = "Welcome to Python!", write code to:
# i) Print the character at index 5.
 # ii) Slice the string to print "Python".

text = "Welcome to Python!"
print(text[5])

print(text[11:17])

#String Methods and Manipulation
 # a) Use appropriate string methods to:
 # i) Convert the string "hello" to uppercase.
# ii) Find the index of the substring "to" in the string "Welcome to Python!".

text2 = "hello"

print(text2.upper())

text3 = "Welcome to Python!"

print(text3.index("to"))

print(text3[8])
print(text3[9])

#) Explain the difference between the following methods:
# strip(); this isuse to remove space at the beginning and end of a character.
# replace(); this is used to replace a specific character.

#String Formatting
# a) Write Python code to display the following message using the format(), string-formatting method:
# My name is John and I am 30 years old.

name ="John"
age = 30

info = "My name is {} and I am {} years old.".format(name, age)

print(info)

# b) Rewrite the same code using an f-string.

info2 = f"My name is {name} and I am {age} years old."
print(info2)

#. String Length
# Write Python code to find the length of the string "Data Science". What is the result?

text4 = "Data Science"

print(len(text4))

#3: Accepting Input and Type Casting
# Accepting Input from Users
# a) Write a Python program that asks the user to input their name and age, and then prints a message using the input values.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"My name is {name},I am {age} years old")

#b) Modify the program to cast the age input into an integer before printing.

age1 = 20
print(type(age1))
num1 = int(age1)
print(type(num1))

#type Casting
 #Convert the following data types in Python and write the resulting values:
# i) Convert 123 (integer) to a string.
 # ii) Convert "45.6" (string) to a float.
 # iii) Convert 10 (integer) to a boolean.

num2 = "123"
print(type(num2))

price2 = 45.6
print(type(price2))

print(bool(10))

#Working with Lists
 # Given the list fruits = ["apple", "banana", "cherry", "orange"], write code to:
# a) Access the first item in the list.
 # b) Slice the list to get the last two items.
# c) Add a new fruit "grape" to the list using the appropriate method .
# d) Remove "banana" from the list using the appropriate method .

fruits = ["apple", "banana", "cherry", "orange"]

print(fruits[0])
print(fruits[2:4])
fruits.append("grape")
fruits.remove("banana")

print(fruits)

# List Methods
 # Explain the following list methods and write an example of each:
# insert(): is a method used to add a new item to the list while stating the accurate position to be place.
# pop():is used to remove an item from the list using the index number.
# index(); is refers to the position given to each items of a specialised element, whereby the first element on the list is zero and range till infinity.

#examples
fruits.insert(3,"mango")
fruits.pop(0)
print(fruits)

fruits.index("cherry")

print(fruits)

#Working with Tuples
 # a) Create a tuple of states in Nigeria Write code to access the second element.
nigeria_states = (
    "Abia", "Adamawa", "Akwa Ibom", "Anambra", "Bauchi", "Bayelsa", "Benue", 
    "Borno", "Cross River", "Delta", "Ebonyi", "Edo", "Ekiti", "Enugu", 
    "Gombe", "Imo", "Jigawa", "Kaduna", "Kano", "Katsina", "Kebbi", "Kogi", 
    "Kwara", "Lagos", "Nasarawa", "Niger", "Ogun", "Ondo", "Osun", "Oyo", 
    "Plateau", "Rivers", "Sokoto", "Taraba", "Yobe", "Zamfara" 
)

print(nigeria_states[1])

 # b) What is the main difference between a list and a tuple in Python?
# The core difference between a Python list and a tuple is their mutability:
#  lists are mutable (changeable), uses square bracket, while tuples are immutable (unchangeable), uses round bracket.
 

