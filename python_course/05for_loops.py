# LOOPS
 
# when we want to perform repetitive task we use loop.
# A loop is a control structure that repeatedly executes a block of code while a specified condition remains true 

# --------------------------------------------------------------------------------------------------------------

# Types of Loops

# for loop - 
# is used when you know till where you wanna go
# A for loop is used to iterate over a sequence and execute a block of code for each item in that sequence 

# while loop - 
# is used with a condition


# ---------------------------------------------------------------------------------------------------------------

# ITERATION is the process of accessing elements one by one from a sequence

# Counting characters

name = "Python"
count = 0
for ch in name:
  count += 1
print(count)

# ---------------------------------------------------------------------------------------------------------------
# FOR LOOP
# for i in range(start, stop, step)

# for i  in range(1,11,1):
# range function is used on numbers

# for strings - for i in a:       
# or use the index values of strings in range functions

# --------------------------------------------------------------------------------------------------------

# print numbers from 10 to 40

for i in range(10,41,1):
  print(i)

# --------------------------------------------------------------------------------------------------------

# print numbers from -10 to 20

for i in range(-10,21,1):
  print(i)

# --------------------------------------------------------------------------------------------------------

# print numbers from 34 to 5

for i in range(34,4,-1):
  print(i)

# ------------------------------------------------------------------------------------------------------------

# Print table of 7

for i in range(7,71,7):
  print(i)

# -------------------------------------------------------------------------------------------------------------

# Take an integer as input print table of it:

n = int(input("Enter your number: "))

for i in range(n,(n*10)+1,n):
  print(i)

# ---------------------------------------------------------------------------------------------------------------------

# for loop with strings

s = "hello how are you"
for i in s:
  print(i)

# finding vowels in a string

text = "Python"
for ch in text:
  if ch in "aeiouAEIOU":
    print(ch)

# ---------------------------------------------------------------------------------------------------------------------

# Counting vowels

name = "Programming"
count = 0
for ch in name:
  if ch in "aeiouAEIOU":
    count += 1
print(count)

# ---------------------------------------------------------------------------------------------------------------------

# counting specific characters 

word = "Banana"
count = 0
for ch in word:
  if ch == "a":
    count += 1
print(count)

# ---------------------------------------------------------------------------------------------------------------------

# Iterating using indexes
# sometimes we need positions as well 

word = "Python"
for i in range(len(word)):
  print(i,word[i])

# ---------------------------------------------------------------------------------------------------------------------

# Print "Hello World" n times 
# use a loop to repeat a print statement("Hello World") based on user input count n.

n = int(input("Enter your number: "))
for i in range(n):
  print("Hello World")

# ---------------------------------------------------------------------------------------------------------------------

# Print number from 1 to n.
# Display numbers in increasing order from 1 up to a given number n

n = int(input("Enter your number: "))
for i in range(1,n+1):
  print(i)

# ---------------------------------------------------------------------------------------------------------------------

# print number from n to 1.
# display numbers in descreasing order from n down to 1

n = int(input("Enter your number: "))
for i in range(n,0,-1):
  print(i)

# ---------------------------------------------------------------------------------------------------------------------

# Sum of natural numbers (1 to n)
# Take input n and calculate the total sum from 1 to n

n = int(input("Enter your number: "))
total = 0
for i in range(1,n+1):
  total += i
print(total)

# ---------------------------------------------------------------------------------------------------------------------

# factorial of a number 
# calculate the factorial (n!) using a loop - multiplying numbers from 1 to n

n = int(input("Enter your number: "))
fact = 1
for i in range(1,n+1):
  fact *= i
print(fact)

# ---------------------------------------------------------------------------------------------------------------------

# Sum of Even & Odd numbers in range
# from 1 to n, find and print the sum of all even and all odd numbers separately

n = int(input("Enter your number: ")) 
odd_sum = 0
even_sum = 0
for i in range(1,n+1):
  if i%2 == 0:
    even_sum += i
  else:
    odd_sum += i
print(f"Odd sum {odd_sum}")
print(f"Even sum {even_sum}")

# ---------------------------------------------------------------------------------------------------------------------

# Print all factors of a number 
# display all numbers that divide the input number exactly (no remainder)

n = int(input("Enter your number: "))

for i in range(1,n+1):
  if n%i == 0:
    print(i) 

# ---------------------------------------------------------------------------------------------------------------------

# Sum of all factors 
# add up all factors found in the previous question 

n = int(input("Enter your number: "))
total = 0
for i in range(1,n+1):
  if n%i == 0:
    total += i
print(total)

# ---------------------------------------------------------------------------------------------------------------------

# Power Calculation (a^b)
# Input base a  and exponent b, calculate the result using loop(without using **)

a = int(input("Enter your base number: "))
b = int(input("Enter your exponent number: "))
power = 1
for i in range(b):
  power *= a
print(power)

# ---------------------------------------------------------------------------------------------------------------------

# Prime number check
# accept a number and check if it is divisible only by 1 and itself (i.e. prime or not)

# approach 1:- 
n = int(input("Enter your number: "))
count = 0
for i in range(1,n+1):
  if n%i == 0:
    count += 1
if count == 1:
  print("unit number")
elif count == 2:
  print("Prime number")
else:
  print("Composite number")

# approach 2:- 
n = int(input("Enter your number: "))

for i in range(2,n//2+1):
  if n%i == 0:
    print("not a prime")
    break
else: 
  print("Prime number")

# ------------------------------------------------------------------------------------------------------------------

# printing a ractangle

for i in range(3):
  for j in range(5):
    print("*", end = " ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# pattern1 : Square

for i in range(4):
  for j in range(4):
    print("*", end = " ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Pattern2: Increasing Triangle

for i in range(1,6):
  for j in range(i):
    print("*", end = " ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Pattern3: Number triangle

for i in range(1,6):
  for j in range(i):
    print(i, end = " ")
  print()

# or

for i in range(1,6):
  for j in range(1,i+1):
    print(j, end = " ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Pattern printing formula

for row in range(...):
  for column in range(...):
    print("Something", end="")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Reverse star triangle

for i in range(5,0,-1):
  for j in range(i):
    print("*", end=" ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Number reverse triangle

for i in range(5,0,-1):
  for j in range(1,i+1):
    print(j, end=" ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Full Pyramid

row = 5
for i in range(row):
  # spaces
  for j in range(row -i - 1):
    print(" ", end = " ")

  # stars
  for j in range(2*i+1):
    print("*", end = " ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Inverted pyramid 

rows = 5
for i in range(rows):
  # spaces
  for j in range(i):
    print(" ", end = " ")
  # stars
  for j in range(2*(rows-i) - 1):
    print("*", end = " ")
  print()

# ------------------------------------------------------------------------------------------------------------------

# Floyd's Triangle

num = 1
for i in range(1,6):
  for j in range(i):
    print(num, end = " ")
    num += 1
  print()

