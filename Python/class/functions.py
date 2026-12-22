# FUNCTIONS💔

# a = 121
# b = 456
# c = 784
# d = 565

copy = a
rev = 0
while a > 0:
  rev = rev * 10 + a%10
  a = a//10

if copy == rev:
  print("Palindrome number")
else:
  print("not a palindrome")

# The problem is we cannot use this code for multiple variables it can be only used for (a)
# solution to this problem is funtion and lets see the syntax
# -----------------------------------------------------------------------------------------------------------
# type of function 

# inbuild functions
# e.g.
# print() 
# input()

# user defined functions

# def hello():
#   print("hello how are you doing?")

# hello()

# parameter and agrument

def palindrome(a): # a is the parament
  copy = a
  rev = 0
  while a > 0:
    rev = rev * 10 + a%10
    a = a//10
  if copy == rev:
    print("Palindrome number")
  else:
    print("not a palindrome")
a = 121
b = 235
c = 781
d = 565
palindrome(a) #a is argument
palindrome(b)
palindrome(c)
palindrome(d)


# fde 
# quantum computing
# humanoids - 
# coding carnival

def brother(name):
  print(f"Hello my name is {name}")
brother("Harsh")

# PARAMETERS AND ARGUMENTS

# you can have multiple argument and parameters
# def addition (a,b,c):
#   print(f"your 3 numbers sum is {a+b+c}")
# addition(12,12,12)

# --------------------------------------------------------------------------------------------------------------

# Types of arguments/paramters

# 1) positional arguments
# Situation 1 -> you have to provide age before name
# you have default/keyword argument -agar ek baar positional argument likh diye toh apan dubra nhi likh skte 
# you cannot use any positional arguments after keywords or arguments

def info(name, age, number, email):
  print(f"your name is {name}")
  print(f"your age is {age}")
  print(f"your number is {number}")
  print(f"your email is {email}")

info(age=23, name= "Akarsh", number=1234567890, email="a@a.com")
info("Akarsh", 25, email="a@a.com", number = 12345678)


# -------------------------------------------------------------------------------------------------------------

# Situation 2 -> you dont have the number of one student 
# here you can use default parameters

def info(name, age, email, number=None ):
  print(f"your name is {name}")
  print(f"your age is {age}")
  print(f"your number is {number}")
  print(f"your email is {email}")

info("Harsh", 23, "harsh@harsh.com")
# after default parameters you cannot write normal parameters

# -------------------------------------------------------------------------------------------------------------

# STACK MEMORY -backtracking, recursion

def Hello1():
  Hello2()
  print("hello1")

def Hello2():
  Hello3()
  print("hello2")

def Hello3():
  Hello4()
  print("hello3")

def Hello4():
  print("hello4")

Hello1()
# agar Hello4 mein Hello1 ko kr diya toh function recursion ho jaeyga

# ----------------------------------------------------------------------------------------------------------

# return keyword

def hello():
  print("How are you")
  return "what is your name"
a = hello()
print(a)


# return is the full stop we cannot use another return statement after one return statement

# ----------------------------------------------------------------------------------------------------------

# print numbers from 1-1000

# you cannot use loop

def numbers(n):
  print(n)
  numbers(n+1)

# numbers(1)
# RecursionError: maximum recursion depth exceeded

def numbers(n):
  if n == 501:
    return None
  print(n)
  numbers(n+1)
numbers(1)


# reverse printing 
# function ko pahle hi call krna 
def numbers(n):
  if n == 501:
    return None
  numbers(n+1)
  print(n)
numbers(1)










# stack -lifo (last in first out)
# queue- fifo (first in first out)
# recursion 
# backtracking


