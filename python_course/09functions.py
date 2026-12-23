# FUNCTIONS

# Functions help break programs into smaller, manageable pieces and allow reuse of the smae logic multiple times. 
# A function is defined using the def keyword followed by the function name and parentheses.
# A function is executed when its name is followed by parenthesis, e.g. greet()
# The function body must be indented below the def line: indentation defines blocks in Python

# Difference between imperative and functional code

# Functional code is modular and reusable. Once defined, a function can be called repeatedly without rewriting the code
# funtional code can be called again and again 

# Syntax of making functin (def keyword)

# def functionname():
#   code
# functionname() -> calling the function 

from ast import arg


def Greet(): #defining a function
  return "Hello greetings from Sheriyans"
print(Greet()) #this is calling the function


# -------------------------------------------------------------------------

# Print v/s Return in function

# Return is used to transfer the result at the place from where the function is called whereas print is the only way to print the output in terminal

# def addition(a,b):
#   print(a+b)
# addition(12,45)
# addition(45,75)
# addition(35,45)

# return transfers a value from the function to the place where the function was called.
# print() only shows the value on the console and does not send it back to the caller
# Functions without a return automatically return None even if they print something 
# print() is for showing information to the user; return passes data to other parts of the program

# ----------------------------------------------------------------------------------

# Palindrome 

# def palindrome(x):
#   rev = 0
#   copy = x
#   while x>0:
#     rev = rev*10 + x%10       
#     x = x//10 

#   if rev == copy:
#     return True 
#   else:
#     return False
# print(palindrome(121))
# print(palindrome(454))
# print(palindrome(234))

# -----------------------------------------------------------------------------------

# PARAMETERS AND ARGUMENTS

# Parameter are a kind of variables we accept in our functions arguments are the values that we pass to those parameters, keywords, arguments, default arguments, default paramters, parameters with values

# Arguments are the actual values supplied to the function during a call, while parameters are pplaceholder defined in the function declaration 
# Parameter are defined in the function header and act as temporary variables that hold the argument values passed during the function call.
# Default arguments have predefined values, so if the caller doesn't provide a value , the default is used 
# Parameters define what a function expects, while arguments are the actual values sent during 
for i in range(2):
    for j in range(2):
        print(i, j)

# -----------------------------------------------------------------------------------------------------------------------

# *ARGS AND **KWARGS 

# *args collect extra positional arguments as a tuple
# **kwargs collect keywords arguments in a dictionary.
# **kwargs stores keywords-value pairs in a dictionary 
# These features make functions more dynamic by accepting a variable number of inputs
