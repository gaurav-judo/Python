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

# STRING METHODS ->

# 1) upper() method - 
# The .upper() method converts all characters into uppercase.

text = "Hello World"
print(text.upper())

# 2) lower() method -
# The .lower() method converts all characters into lowercase.

text = "PYTHON"
print(text.lower())

# 3) capitalize() method - 
# The .capitalize() method capitalizes only the first characters

name = "sheriyans"
print(name.capitalize())

# 4) title() method - 
# The .title() method converts first letter of every word into uppercase

text = "python programming language"
print(text.title())

# 5) swapcase() method -
# The .swapcase() method reverses character cases

text = "PyThoN"
print(text.swapcase())

# 6) strip() method - 
# The .strip() method reverses character cases 

text = "  Python  "
print(text.strip())

# lstrip() and rstrip()
# lstrip removes left spaces and rstrip removes right spaces. 

# 7) replace() method -
# The .replace() method is used for replacing text 

text = "I like Java"
print(text.replace("Java", "Python"))

# 8) find() method -
# The .find() method returns the index of the first occurence of a substring.

text = "Python Programming"
print(text.find("Pro"))
# >> here the output is 7 because "Pro" start at index 7

# 9) count() method- 
# The .count() method returns how many times a specific substring appears in a string.

text = "Python Python Java"
print(text.count("Python"))
# >>> output - 2

# 10) startswith() method - 
# The .startswith() method checks beginning 

file = "photo.png"
print(file.startswith("photo"))
# >>> output - True

# 11) endswith() method - 
# The .endswith() method checks ending

file = "photo.png"
print(file.endswith("png"))
# >>> output - True

# 12) split() method - 
# The .split() method breaks string into list 

text = "Python Java C++"
print(text.split())
# >>> output - ['Python', 'Java', 'C++']

# 13) join() method - 
# The .join() method join into string (just opposite of split)

words = ["Python", "Java"]
print(" ".join(words))
# >>> output = Python Java

# 14) len() method - 
# len() returns the total number of characters (including spaces and symbols) in a string

text = "Python Programming"
print(len(text))

# The .isdigit() method checks if all characters in a string are digits