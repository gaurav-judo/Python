# List 

# syntax of list

# l = []
# print(type(l))
# -----------------------------------------------------------------------------------------------------------------

# l = [12,13,14,15,16,18]
# print(l)

# Superpowers of list 

# 1) Heterogenous nature - a list can store any kind of data type at the same time
# e.g. 
# a = [12,34.2,"hello",[1,2,3], True, (1,2)]
# print(a)

# 2) ordered 
# a = [10,20,30,40,50]
# print(a[0])
# print(a[0:3])

# 3) Mutable -
# You can change any value of list 
# a = [10,20,3,40,50]
# a[2] = 30
# print(a)

# 4) Duplicates
# list can store duplicates items
 
# a = [12,12,12,12,12,12,12]

# List traversing 
# a = [10,20,30,40,50,60]

# method1 -> traversing over elements

# for i in a:
#   print(i)

# method2 -> iterating over index

# for i in range(5):
#   print(a[i])


# for i in range(len(a)):
#   print(f"{i} -> {a[i]}")

# -------------------------------------------------------------------
# to know how to know methods

# print(dir(list))
# help(list)

# ----------------------------------------------------------------------------------------------

# methods 
# append()
# a = [10,20,30,40]
# a.append(50)
# print(a)

# clear()
# copy()
# count()
# extend()
# index()
# insert()
# pop()
# remove()
# reverse()
# sort(reverse=True )

# a = [10,20,30,40]
# a.extend(range(100,1001,100))
# a.extend("hello")
# a.extend([12,32,54])
# print(a)
# ----------------------------------------------------------------------------------------------

# Reverse list 

# a = [10,20,30,40,50]
# b = len(a)-1
# for i in range(len(a)//2):
#   a[i],a[b] = a[b],a[i]
#   b = b-1
# print(a)

# or 
# a = [10,20,30,40,50]
# b = []
# for i in range(len(a)-1,-1,-1):
#   b.append(a[i])
# print(b)

# ----------------------------------------------------------------------------------------------
 
# Palindromic List

# a = [10,20,30,40,50,40,30,20,10]
# b = []
# for i in range(len(a)-1,-1,-1):
#   b.append(a[i])
# if a == b:
#   print("palindromic list")
# else:
#   print("not palindromic list")


# a = [10,20,30,40,50,40,30,20,10]

# b = True
# for i in range(len(a) // 2):
#   if a[i] != a[len(a)-1-i]:
#     b = False
#     break

# if b:
#   print("palindromic list")
# else:
#   print("not palindromic list")

a = [10,20,30,40,50,40,30,20,10]

v = len(a)-1
for i in range(len(a) // 2):
  if a[i] == a[v]:
    v = v-1
    continue
  else:
    print("not a palindromic list")
    break
  
else:
  print("Palindromic list")




# ----------------------------------------------------------------------------------------------




# Data Structures
# list 
# Tuple
# Set
# Dictionary


# Stack
# Queue
# Linked list
# tree
# graph
