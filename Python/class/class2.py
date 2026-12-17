# STRINGS
# A string is a sequence of characters enclosed inside quotes

a = "NATURE"
print(a)

# ---------------------------------------------------------------------------------------------------------------------------

# STRING INDEXING - every string has its index eg- "Hello"

#  0  1  2  3  4  
#  H  e  l  l  o
# -5 -4 -3 -2 -1

language = "Python"
print(language[0]) # >>> P

# --------------------------------------------------------------------------------------------------------------------------

# STRING SLICING - is the process of extracting a position of a string using indexes
# a = "qwerty"
# a[start:stop:step]

a = "Sheriyans Coding"
print(a[0:9:1])

# There are default values aswell
print(a[::]) #will print full string 

# IMMUTABLE NATURE -> you cannot change the string  

# What is formatted string -> 
age = 21
print(f"Hello my age is {age}")

# -------------------------------------------------------------------------------------------------------------------------------

# What are escape sequences -> \n, \b, \t etc.
# \n - ends the line

a = "Hello my name is gaurav. \n I am 21 years old"
print(a)

# \t - uses tabs 5 spaces

a = "Hello  my name is \t gaurav "
print(a)

# \b - uses backspaces 
# What is raw string - it is a type of string we no escape sequence works
print(r"hello my name is\b and my age is 23")

# ----------------------------------------------------------------------------------------------------------------------------

# TYPE CONVERSION 
# When we have to convert one datatype to another we use type conversion

# int() - converts the datatypes to integers
# float() - converts the datatypes to float 
# str() - converts the datatypes to string
# bool() - converts the datatypes to boolean

a = 23
print((type(a)))
a = str(a)
print((type(a)))

# There are total 8 falsy values -> 0, 0.0, False, "", [], {}, ()

# -------------------------------------------------------------------------------------------------------------------------------

# INPUTS - is the data provided by the user to the program

# No matters what the user enters, inpunt() always returns data as string

name = input("Hello what is your name?")
print(f"My name is {name}")
# ------------------------------------------------------------------------------------------------------------------------------

# The .lower() method converts all uppercase characters to lowercase.
# The .upper() method converts all lowercase characters to uppercase.
# The .count() method returns how many times a specific substring appears in a string.
# The .find() method returns the index of the first occurence of a substring.
# len() returns the total number of characters (including spaces and symbols) in a string
# The + operator joins two or more strings into one continuous string  
# The .isdigit() method checks if all characters in a string are digits