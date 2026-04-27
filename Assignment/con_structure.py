#control structure
score = 65
if score >= 60:
    print("succeed")

Age = 22

if Age >= 25:
    print("Adult")
else:
    print("minor")

num = 7

if num % 2 == 1:
    print("odd")
else:
    print("even")

score1 = 55
if 70 < score1 < 100:
    print ("Grade A")
elif 60 < score1 < 69:
    print("Grade B") 
elif 50 < score1 < 59:
    print("Grade C")
else:
    print("failed")

#classwork
#write a programme that has the user to write temperature, if temperature is above 
#31 to 100. print hot temp, if temp is btw 20 to 30, print normal temp. if temp is between 
# zero to 19, print cold temp. otherwise abnormal temp.

temp = int(input("Enter the temp:"))
if 31 <= temp <= 100:
    print("hot temp")
elif 20 <= temp <= 30:
    print("normal temp")
elif 0 <= temp <= 19:
    print("cold temp")

#control structure2
counter = 0
while counter <= 5:
    print(counter)
    counter += 1
print("looping is finished...")

num = 0
while num <= 20:
    if num % 2 == 0:
        print(num)
    num += 1
print("end of program...")

num1 = 1
while num1 <= 10:
    if num1 == 7:
        #print(f"skipping value of {num1}")
        num1 += 1
        continue
        print(num1)
        num1 += 1
