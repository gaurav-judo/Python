# DATA STRUCTURE
# Data Structure are a type of storage in which we can store multiple values
# Lists in python are created using square brackets [], allowing storage of multiple values

# In-Built data structures
# List
# Tuple
# Set
# Dictionary 

# Customised Data Structure 
# Stack, queue, linked list, trees, graph.......

# ------------------------------------------------------------------------------------------------------------------

# LISTS 

# When we wnat to store multiple values in a variable we use list 

# Syntax of list - we will use square brackets ([ ]) to store values 

a = []
print(type(a))

# -----------------------------------------------------------------------------------------------------------------------

# SuperPower of Lists

# 1) Heterogenous nature - a list can store any kind of data type at the same time
# A list can include integers, strings, floats and even other data structures, making it heterogenous
# e.g. 
a = [12,34.2,"hello",[1,2,3], True, (1,2)]
print(a)

# 2) Duplicates
# list can store duplicates items
 
a = [12,12,12,12,12,12,12]

# 3) Mutable -
# You can change any value of list 
# Lists are mutable, meaning you can update, delete, or insert new values into an existing list 
a = [10,20,3,40,50]
a[2] = 30
print(a)

# 4) ordered 
a = [10,20,30,40,50]
print(a[0])
print(a[0:3])

# -----------------------------------------------------------------------------------------------------------------------

# List Slicing -
# list slicing follows the same syntax as string slicing: list [start:stop:step]
# List traversing - 
a = [10,20,30,40,50,60]

# method1 -> traversing over elements

for i in a:
  print(i)

# method2 -> iterating over index

for i in range(5):
  print(a[i])

# -----------------------------------------------------------------------------------------------------------------------

# REFERENCE COPY
# location copy karta hai 

a = [10,20,30,40]
b = a
b[0] = 100
print(a) 
print(b)
# Here we are copying the list nd changes we made in b is also visible in a so this is reference

# SHALLOW COPY

a = [10,20,30,40]
b = a.copy() #Returns a shallow copy of a list
b[0] = 100
print(a)
print(b)

# DEEP COPY
import copy
a = [10,20,30,40]
b = copy.deepcopy(a)
b[0] = 100
print(a)
print(b)

# ---------------------------------------------
import copy 
a = [[10,20],[30,40]]
b1 = a.copy()               # Shallow Copy
b2 = copy.deepcopy(a)       # Deep Copy

b1 [0] [0] = 999
b2 [1] [0] = 888

print("Original", a)
print("Shallow", b1)
print("Deep", b2)

# -----------------------------------------------------------------------------------------------------------------------

# List Methods
# help(list) // to know all the methods

# append() - append object to the end of the list
# The append() method is used to add a new element to the end of the list 
a = [10,20,30,40]
a.append(50)
print(a)

# clear() - Remove all items from list
a = [10,20,30,40]
a.clear()
print(a)

# count() - return number of occurences of value
a = [10,20,30,40,10,10]
print(a.count(10)) 

# index() - return first index of value
a = [10,20,30,40,10,10]
print(a.index(10)) 

# insert() - insert object before index
a = [10,20,30,40]
a.insert(2,45)
print(a)

# pop() - remove and return item at index(default last)
a = [10,20,30,40]
popped = a.pop()
print(a)
print(popped)

a = [10,20,30,40]
popped = a.pop(0)
print(a)
print(popped)

# remove() - remove first occurence of value
a = [10,20,30,40]
a.remove(10)
print(a)

# reverse() - reverse in place
# sort() - sort the list in ascending order and return None.

a = [10,20,30,40,67,48,98,102]
a.sort()
print(a)

# -----------------------------------------------------------------------------------------------------------------------

# Question1
# Sum & Average of list 
# Create a  list of numbers, then calculate and print the total sum and average 

a = [10,20,30,40,50]
sum = 0
for i in a:
  sum += i
print(f"Sum is {sum}")
print(f"Average is {sum/len(a)}")

# -----------------------------------------------------------------------------------------------------------------------

# Question2
# Maximum Element with index 
# find the largest element in the list along with its position (index)

a = [1,25,65,84,35,45]
max = a[0]
index = 0
for i in range(len(a)):
  if a[i] > max:
    max = a[i]
    index = i
print(f"your largest number is {max} at index {index}")

# -----------------------------------------------------------------------------------------------------------------------

# Question3
# Second Greatest element
# identify the second largest element in the list without sorting directly

a = [5,54,84,3,14,33,65,48,53]
max = a[0]
max2 = a[0]
index = 0
index2 = 0

for i in range(len(a)):
  if a[i] > max:
    max2 = max
    max = a[i]
    index2 = index
    index = i
  elif a[i] > max2:
    max2 = a[i]
    index2 = i
print(f"second greatest is {max2} at {index2}")

# -----------------------------------------------------------------------------------------------------------------------

# Question4
# Check if List is sorted (Increasing )
# verify whether the list elements are in ascending order

a = [12,13,14,15,23,26,28,35,45,56,62,89,90]
for i in range(len(a) - 1):
  if a[i] < a[i+1]:
    continue
  else:
    print("Your list is not sorted ")
    break
else:
  print("List is sorted")

# -----------------------------------------------------------------------------------------------------------------------

# Question5
# Left rotation by 1
# shift all elements one position to the left, with the first element moving to the end

a = [10,20,30,40,50]
for i in range(len(a)-1):
  a[i],a[i+1] = a[i+1],a[i]
print(a)

# -----------------------------------------------------------------------------------------------------------------------
# right rotation 

a = [10,20,30,40,50]
for i in range(len(a)-1,0,-1):
  a[i],a[i-1] = a[i-1],a[i]
print(a)

# -----------------------------------------------------------------------------------------------------------------------

# Question6
# Left Rotation by k 
k = int(input("how many time you want to rotate"))
a = [10,20,30,40,50]
for i in range(k):  
  for i in range(len(a)-1,0,-1):
    a[i],a[i-1] = a[i-1],a[i]
print(a)

# -----------------------------------------------------------------------------------------------------------------------

# Question7
# Reverse List (In-Place)
# Reverse the entire list without using extra space(i.e., swap elements)

a = [10,20,30,40,50]
b = len(a)-1
for i in range(len(a)//2):
  a[i],a[b] = a[b],a[i]
  b = b-1
print(a)

# ----------------------------------

a = [10,20,30,40,50]
b = []

for i in range(len(a)-1,-1,-1):
  b.append(a[i])
print(b)

# -----------------------------------------------------------------------------------------------------------------------

# Question8
# Linear Search 
# Search for a given element by checking each element one by one 

a = [23,15,65,14,25,68,49]
search = 68
for i in range(len(a)):
  if a[i] == search:
    print(f"element found at index {i}")
    break
else:
  print("sorry no such element exist")

# -----------------------------------------------------------------------------------------------------------------------

# Question9
# Binary Search 
# Efficiently search for an element in a sorted list using the divide-and-conquer approach

a = [12,14,16,24,29,35,48,67,70,89,90,93]
search = 48
start = 0
last = len(a)-1
mid = (start+last)//2

while start <= last:
  if a[mid] == search:
    print(f"element found at index {mid}")
    break
  elif a[mid] < search:
    start = mid+1
    mid = (start+last)//2 
  elif a[mid] > search:
    last =  mid-1
    mid = (start+last)//2
else:
  print("Sorry no such element exist")

# -----------------------------------------------------------------------------------------------------------------------

# Question10
# Bubble sort 
# Sort the list by repeatedly swapping adjacent elements if they are in the wrong order

a = [12,5,98,87,998,214,142,102,35,56,26]

for j in range(len(a)-1):
  for i in range(len(a)-1-j):
    if a[i] > a[i+1]:
      a[i], a[i+1] =a[i+1],a[i]
print(a)
  
# -----------------------------------------------------------------------------------------------------------------------

# Question11
# Selection Sort 
# Sort the list by selecting the smallest element in each pass and placing it in the correct position

a = [12,5,98,87,998,214,142,102,35,56,26]

for i in range(len(a)-1):
  j = i+1
  min = i
  for k in range(j,len(a)):
    if a[k] < a[min]:
      min = k
  a[i], a[min] = a[min], a[i]
  print(a)
