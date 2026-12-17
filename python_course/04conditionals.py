# CONDITIONALS STATEMENTS
# A conditional statement allows a program to execute different blocks of code based on whether a condition is True or False.

# CONTROL FLOW (IF, ELIF, ELSE)
# The if-else structure is used to control the flow of execution based on conditions.
# used to control the flow of your program
# the if-else statement allows a program to execute one block of code when a condition is True and another block when the condition is False.
# The else block runs when all previous conditions fail, and it cannot have a condition itself
# Python uses indentation (usually 4 spaces) to define code blocks under if, else, loops etc..
# If no if or elif condition is True, the else block executes by default 

age = int(input("Please tell your age: "))
if age >= 18:
  print("Hello you can vote")
else:
  print("Sorry you cannot vote")

# if a == b:
#   print("Hello")

# indentation is a 5 space blocks used to write inside if and else.

# The pass statement acts as a placeholder when you don't want to execute any code
# Pass is used when you don't want to write anything inside else is the final stop
# else will not be accepting any conditons 

# ------------------------------------------------------------------------------------------------------------------

# Ternary Operator
a = int(input("Enter a number"))
"even" if a%2 == 0 else "odd"

# --------------------------------------------------------------------------------------------------------------------

# ELIF Statement
# when  you want to use multiple conditions 
# It allows python to check another condition when the previous condition is False
# The elif keyword lets you check another condition when first one is false


money = int(input("please give me 10, 20 or 30 rs or above"))

if money == 10:
  print("I will have a chocobar")
elif money == 20:
  print("I will have a mango dolly")
elif money == 30:
  print("I will have a cone")
else: 
  print("I will have a full course meal")

# -------------------------------------------------------------------------------------------------------------------

a = 10
b = 40
c = 30

if a > b and a > c:
  print("A is the largest number")
elif b > a and c > a:
  print("B is the largest")
else:
  print("C is the largest number")

# ----------------------------------------------------------------------------------------------------------

# Question1. Compare Two Numbers 
# Take two user inputs and determine which number is greater - or if they're equal.

a = float(input("Please tell first number: "))
b = float(input("Please tell second number: "))

if a > b:
  print(f"{a} is greater than {b}")
elif b > a:
  print(f"{b} is greater than {a}")
else:
  print(f"{a} is equal to {b}")

# ----------------------------------------------------------------------------------------------------------

# Question2. Greet by Gender (m/f)
# Accept a gender inpnut ("m" or "f") and print a greeting like "Hello Sir" or "Hello Ma'am"
# make it case sensititve
# if invalid input print wrong input

gen = input("Please tell your gender in character(m,f): ")

if gen == "m" or gen == "M":
  print("Hello sir how are you")
elif gen == "f" or gen == "F":
  print("Hello ma'am how are you")
else:
  print("Wrong input only provide m or f")

# --------------------------------------------------------------------------------------------------------------

# Question3. Even or odd checker 
# Accept a number from the user and check whether it's even or odd using modulo (%)  

num = int(input("Enter a number: "))

if num%2 == 0:
  print("Even number")
else: 
  print("Odd number")

# --------------------------------------------------------------------------------------------------------------------

# Question4. Voting Eligibility
# Input name and age. If age >= 18, print "eligible for vote". If not print how many years are left to become eligible 

name = input("Please tell your name: ")
age = int(input("Please tell your age: "))

if age >= 18:
  print(f"Hello {name} you can vote.")
else:
  print(f"Hello {name} you can vote after{18-age}years")

# ----------------------------------------------------------------------------------------------------------------

# Question5. Day number to Day name
# Take a integer (1-7) and print the corresponding weekday (1 = monday, 2 = tuesday,....7 = sunday). handle invalid input too 

a = int(input("PLease tell your day (1-7): "))
if a == 1:
  print("Monday")
elif a == 2:
  print("Tuesday")
elif a == 3:
  print("Wednesday")
elif a == 4:
  print("Thursday")
elif a == 5:
  print("Friday")
elif a == 6:
  print("Saturday")
elif a == 7:
  print("Sunday")
else:
  print("Sorry invalid input ")

# -------------------------------------------------------------------------------------------------------------------

# Question6. Greatest of three numbers
# Accept three numbers and find the greatest one among them using nested if-else
# Also find two are equal and also find if all are equal

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a == b and b == c:
  print("all numbers are equal")
elif a == b or b == c or c == a:
  print("any 2 numbers are equal")
elif a > b and a > c:
  print(f"{a} is the greatest number")
elif b > a and b > c:
  print(f"{b} is the greatest number")
else:
  print(f"{c} is the greatest number")

# -----------------------------------------------------------------------------------------------------------------------

# Question7. Leap Year checker
# Input a year  and chech if it's a leap year using proper rules: divisible by 4, not by 100 unless divisible by 400.

year = int(input("Enter a year: "))

if (year % 4 == 0 and year%100 != 0) or year%400 == 0:
  print("leap year")
else: 
  print("not a leap year")

# -------------------------------------------------------------------------------------------------------------------------------

# Question8. Shop discount calculator
# Ask for purchase amount. Apply discounts based on thresholds: e.g., above Rs1000 -> 10% off, above 5000 -> 20% off. Print Final Bill  

bill = int(input("Please tell your total amount: "))

if bill >= 1000 and bill <= 4999:
  print(f"you got a discount of 10% your final amount is {(bill * 90)/100}")
elif bill >= 5000:
  print(f"you got a discount of 20% your final amount is {(bill * 80)/100}")
else:
  print("Sorry no discount for you")

# --------------------------------------------------------------------------------------------------------------------------

# Question9. Vowel and consonants
# Accept a single alphabet character and check if it's a vowel (a, e, i , o, u ) or consonants

char = input("Please tell your alphabet")

if char in "aeiouAEIOU":
  print("Its a vowel")
else:
  print("its a consonants")