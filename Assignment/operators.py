#Arithmetric operators
num1 = 20
num2 = 10

total = num1 + num2
print("Addition of num1 + num2 is", total)

total = num1 - num2
print("Subtraction of num1 - num2 is", total)

total = num1 * num2
print("Multiplication of num1 * num2 is", total)

total = num1 / num2
print("Divison of num1 / num2 is", total)

total = num1 ** num2
print("Exponential of num1 ** num2 is", total)

total = num1 % num2
print("Modulus of num1 % num2 is", total)

total = num1 //num2
print("Floor division of num1 // num2 is", total)

#comparison oprator
print(num2 < num1)
print(num1 > num2)
print(num2 >= num1)
print(num2 <= num2)
print(num1 != num2)

#logical operators
print('logical operators')
print((10 > 8) and ( 6 < 8))
print((-22 < -12) and (-8 > -5))
print(30 < 20) or (8 > 18)
print(18 >= 2) or (12 > 8) 
print(not(28 > 30))
print(not(20 < 25))

age = 20
print((age > 22) and (age < 30))
print((age <= 12) or (age >= 12))

#membership operators
phones = ('blackberry', 'iphone', 'nokia', 'itel', 'techno')
print('iphone' in phones)
print('iphone' not in phones)

print('infinix' in phones)
print('infinix' not in phones)

#bitwise operators
print(3 & 5)
print(10 & 4)
print(6 | 3)
print(10 | 4)
print(~5)
print(~9)
print(6 ^ 3)
print(8 ^ 4)
print(6 << 2)
print(5 << 3)

#tenary operator
price = 5000
price_condition = "good" if price >= 5000 else "bad"
print(price_condition)

price_condition2 = "good" if price < 5000 else "bad"
print(price_condition2)

#Assignment operators
a = 11
b = 2

a = 11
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

#working with strings
text = "python is a good programming language"

print(text[5])
print(text[17])
print(text[32])
print(text[-17])

print(text[0:2])
print(text[3:5])

print(text[0:25:3])

text2 = "language"
print(text2[0:4])
print(text2[-5:-1])
print(text2[-6:-8])

text3 = "  she is brilliant  "
print(text3.upper())
print(text3.lower())
print(text3.title())
print(text3.strip())
print(text3.find('b'))

print(text3.replace("brilliant", "pretty"))

text4 = "we are doing well"
print(text4.capitalize())

#concatenation