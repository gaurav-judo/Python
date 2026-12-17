# OPERATORS

# Arithmetic Operators
# Assignment Operators
# Comparison Operators
# Logical Operators
# Identity Operators
# Membership Operators
# Bitwise Operators

# Operators are building blocks of an expression 

# ------------------------------------------------------------------------------------------------------------------------

# ARITHMETIC OPERATORS

# used for mathematical calculations
#  (+, -, *, /, //, **, %)

# +  Addition
# -  Subtraction
# *  Multiplication
# /  Division
# // Floor division
# %  Modulus 
# ** Exponent

# +  Addition
# Used to add values
a = 10
b = 20
print(a+b)

a = 12
a = a + 12
# a += 12

# String also use some operators but working is different
# Concatenation (+)
a = "hello" 
b = "brother"
print(a + b)


# -  Subtraction
# used to subtract values

a = 20
b = 5
print(a-b)

# *  Multiplication
# used for multiplication 
a = 5
b = 4
print(a*b)

# Multiplication with String
print("Hi"*5)
# Multiplication (*)
print("hello"*10)


# /  Division
# used for normal division
# The / operator always returns a float, even if both numbers are integers

a = 10
b = 2
print(a/b)

# // Floor division
# // performs floor division, meaning it divides two number and removes the decimal part
# // discards the decimal portion, 7//3 is 2

a = 10
b = 3
print(a//b)

# %  Modulus 
# The modulus operator % returns the remainder after division

a = 10
b = 3
print(a%b)

# ** Exponent
# ** is the exponentiation operator that raises one number to the power of another 

a = 2
b = 3
print(a**b)

# -----------------------------------------------------------------------------------------------------------------------

# ASSIGNMENT OPERATORS - assign values 

# x = 10

# compound assignment operators 
# += add assign
# -= subtract and assign
# *= multiply and assign
# /= divide and assign

x = 10
x += 5
print(x)
# The operator += is an augmented assignment operators that adds and assigns in one step

# ------------------------------------------------------------------------------------------------------------------------

#  COMPARISON OPERATORS
# Result will be always in boolean (True or False)
# Every comparision operation (like <, > ==) returns either True or False 
# >= checks if one value is greater than or equal to another.

# Type of Comparison Operator
# ==, !=, >, <, <=, >=

# == equal
# != not equal 
# > greater than
# < less than
# >= greater/equal
# <= less/equal

# == compares two values for equality. = is used for assignment, not comparison
# != returns True if the operands are not equal

a = 12
b = 45
print(b < a)

print(12 == 12) # True
print(12 != 12) # False
print((12 == 12) != True) #False
  
# ------------------------------------------------------------------------------------------------------------------------

# LOGICAL OPERATOR

# and , or and not  operator

# AND operator
# The AND operator returns True only when every condition evaluates to True.
print(12 == 12 and 56 < 100 and 12 == 12 and 13 == 13) # True 

# OR operator
# The OR operator checks multiple conditions and return true 
print(12 == 56 or 45 == 89 or 34 == 78 or 45 == 45) # True 

# NOT operator 
# Joh bhi true hoga usko false bna dega aur joh false hoga usko true
print(not 12 == 12) # False
print(not 12 == 12 == False) # True 

# --------------------------------------------------------------------------------------------------------------------

# IDENTITY OPERATORS
# used to compare object identity

# is     - same object
# is not - different object

a = [1,2]
b = [1,2]
print(a == b)
print(a is b)

# --------------------------------------------------------------------------------------------------------------

# MEMBERSHIP OPERATORS
# in     - exists 
# not in - does not exist

text = "Python"
print("P" in text)

# ----------------------------------------------------------------------------------------------------------------