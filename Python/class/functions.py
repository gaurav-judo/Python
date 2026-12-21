# FUNCTIONS💔

# a = 121
# b = 456
# c = 784
# d = 565

# copy = a
# rev = 0
# while a > 0:
#   rev = rev * 10 + a%10
#   a = a//10

# if copy == rev:
#   print("Palindrome number")
# else:
#   print("not a palindrome")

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

