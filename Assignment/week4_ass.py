#Question 1: Positive or Negative
#Write a program that checks whether a number entered by the user is positive, negative, or zero.

num = 0
num = int(input("Enter the num... "))
if num > 0:
    print("postive")
elif num < 0:
    print("negative")
else:
    print("zero")

#Question 2: Voting Eligibility
#Ask the user to enter their age. If the age is 18 or older, print "Eligible to vote", otherwise print "Not eligible".

age = int(input("Enter your age... "))
if age  >= 18:
    print("ELIGIBLE TO VOTE")
else:
    print("NOT ELIGIBLE TO VOTE")

   # Question 3: Maximum of Two Numbers
#Write a program that asks for two numbers and prints the greater one using if...else.

numb1 = 0
numb2 = 0
numb1 = int(input("Enter numb1: "))
numb2 = int(input("Enter numb2: "))
if numb1 > numb2:
    print(numb1)

else: 
    numb2 < numb1
    
    print(numb2)


#Question 4: Even or Odd
#Ask the user for a number and print whether it's even or odd.

numb3 = int(input("Enter any number "))
if numb3 %  2 == 1:
    print("odd number")
else:
    print("even number")

#Question 5: Grading System
#Ask for a score between 0–100 and assign a grade using:

#A: 90–100

#B: 80–89

#C: 70–79

# D: 60–69

#F: below 60

#Use if...elif...else.

score = 0
score = int(input("Enter your score here "))
if 90 <= score <= 100:
    print("GRADE A")

elif 80 <= score <= 89:
    print("GRADE B")

elif 70 <= score <= 79:
    print("GRADE C")

elif 60 <= score <= 69:
    print("GRADE D")

else: 
      print("GRADE F")


 #Question 6: Leap Year Checker
#Ask the user to enter a year. Check if it's a leap year using the condition:


year = int(input("Enter a year "))
if(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f' {year} is a leap year!')
else:
    print(f' {year} is not a leap year!')




#Question 7: Number in Range
#Check whether a number is between 10 and 50 (inclusive). Print "In range" or "Out of range".

range1 = 0
range1 = int(input("Enter any number "))

if 10 <= range1 <= 50:
    print("IN RANGE")
else:
    print("OUT OF RANGE")



#Question 8: Login Verification
#Set a predefined username and password. Ask the user to enter both. Print "Access granted" if correct, else "Access denied"

username = "Tosin"
password = "Gift"

name = input("Enter username ")
pswd = input("Enter password ")

if name == username and pswd == password:
    print("ACCESS GRANTED")

else:
    print("DENIED")


#Question 9: Print Numbers 1–10 (While Loop)
#Use a while loop to print numbers from 1 to 10.

counter = 0
while counter <= 10:
    print(counter)
    counter += 1

    
#Question 10: Countdown Timer
#Use a while loop to count down from 10 to 1, and print "Lift off!" after the loop.

counter1 = 10
while counter1 >= 1:
    print(counter1)
    counter1 -= 1
print("LIFTING OFF")


#Question 11: Break on Condition
#Use a while loop to print numbers from 1 upwards. Stop (use break) when the number reaches 7.

number = 1
while True:
    if number == 7:
        break
    print(number)
    number += 1


#Question 12: Skip Multiples of 3
#Use a for loop with range(1, 21) to print all numbers except multiples of 3 using continue.

for num1 in range(1, 21):
    if num1 % 3 == 0:
        continue
    print(num1)



#Question 13: Sum of Even Numbers
#Use a for loop to find the sum of all even numbers from 1 to 50.
total = 0
for num2 in range(1, 51):
    if num2 % 2 == 0:
        total += num2
print("sum of even numbers from 1 to 50 is:", total)
 

# Question 14: Multiplication Table
# Ask the user for a number and print its multiplication table up to 12 using a for loop.

#numbers = int(input("Enter a number: "))
for i in range(1, 13):
    result = num* 1
    print(num, "x", i, "=", result)


#Question 15: List Comprehension – Square Numbers
#Create a list of square numbers from 1 to 10 using list comprehension and print it.
square = []
for i in range (1, 10):
   square = [i**2 for i in range(1, 11)]
print(square)
