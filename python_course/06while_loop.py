# WHILE LOOPS
# Works on the basis of condition
# syntax - while condition:
# This loop will stop when the condition becomes false

# a = 0
# while a<10:
#   print(a)
#   a = a+1
# --------------------------------------------------------------------------------------------------------

# BREAK, CONTINUE, ELSE in loops 

# Break - Breaks the loops whenever key word encountered
# The break statement immediately terminates the nearest loop

i = 1
while i <= 10:
  if i == 5:
    break
  print(i)
  i += 1
# 1 2 3 4

# Continue - Stops a particular iteration whenever continue is encountered it will not stop the loop
# Continue statement stops the current iteration and moves directly to the next iteration 

i = 0
while i < 10:
  i += 1
  if i == 5:
    continue
  print(i)
# 1 2 3 4 6 7 8 9 

# Else - if a break keywords is encountered use block will not excute, But if no break is encountered else block will excute definitely execute

# for i in range(1,6):
#   if i == 8:
#     break
#   print(i)
# else: 
#   print("no break executed")

# PASS - pass is a null statement that performs no actions 

# --------------------------------------------------------------------------------------------------------

# Question1 
# Print each digit (Reverse Order)
# Break a number into individual digits and print them starting from the last digit

# n = int(input("Enter your number: "))

# while n>0:
#   print(n%10)
#   n = n//10
  
# --------------------------------------------------------------------------------------------------------

# Question2
# Sum of all digits - add all the digits of a number (e.g. 123 -> 1+2+3 = 6 )

# n = int(input("Enter your number: "))
# sum = 0
# while n > 0:
#   digit = n%10
#   sum += digit
#   n = n//10

# print(sum)

# --------------------------------------------------------------------------------------------------------

# Question3
# Reverse a number - input a number and reverse its digits(e.g. 123-> 321)

# n = int(input("Enter your number: "))
# a = 0
# while n>0:
#   a = a*10 + n%10
#   n = n//10
# print(a)

# --------------------------------------------------------------------------------------------------------

# Question4
# Palindrome number check - 
# check if a number reads the same forward and backward (e.g.121, 12321)

# n = int(input("Enter your number: "))
# copy = n
# a = 0
# while n>0:
#   a = a*10 + n%10
#   n = n//10
# if a == copy:
#   print("Palindrome number")
# else:
#   print("Not a palindrome number")

# --------------------------------------------------------------------------------------------------------

# Question5
# Automorphic number- a number is automorphic if its square ends with the number it self (eg:- 5^2 = 25 and 76^2 == 1776).check and print the result

# a = int(input("Enter your number: "))
# copy = a
# square = a**2
# count = 0
# while a>0:
#   count += 1
#   a = a//10
# extract =square%(10**count)
# if extract == copy:
#   print("Number is automorphic")
# else:
#   print("Not an automorphic number")

# ------------------------------------------------------------------------------------------------------------------

# while loop with user input 

password = " "
while password != "python123":
  password = input("Enter your password: ")
print("Login successfully")