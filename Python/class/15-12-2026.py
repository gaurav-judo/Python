# Strong number -
# A Strong Number is a number whose sum of factorials of its digits is equal to the original number.

# let 145 be one number
# and 1! 4! and 5! = ka sum 1 + 24 + 120 = 145

# take an input
# separate a digits and print
# find factorials and sum is same as the number

# n = int(input("Enter a number: "))
# copy = n

# sum = 0
# while n > 0:
#   z = n%10
#   fact = 1
#   for i in range(1, z+1):
#     fact = fact * i # we are running this line 10 times
#   sum = sum + fact
#   n = n//10

# if copy == sum:
#   print("your number is strong")
# else:
#   print("number is not strong")
# ---------------------------------------------------------------------------

# find all the digits that are prime in a number

# n = int(input("enter a number: "))
# copy = n

# while n > 0:
#   z = n%10
#   if z == 2 or z == 3 or z == 5 or z == 7:
#     print(z)
  
#   n = n//10
  
# ---------------------------------------------------------------------------------------------

#      


# for i in range(2, n + 1):
# 	for j in range(2, i):
# 		if i % j == 0:
# 			break

# n = 17
# for i in range(2, n // 2 + 1):
# 	if n % i == 0:
# 		print("not a prime number")
# 		break
# else:
# 	print("prime")
  
a = int(input("Enter a number"))

for j in range(2, a+1):
  n = j
  for i in range(2, n // 2+1):
    if n%i == 0:
      break
  else:
   print(n)


      # O(n^2)


# print all the strong number in a range (1 - n)