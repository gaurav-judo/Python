# WHILE  - when we don't know how many time the loops will run (end point)

# a = 0
# while a <= 100:
#   print(a)
#   a = a+2

# Print digit separately
# n = 451
# n = str(n)

# for i in n:
#   print(i)

# n = 451
# print(n%10)
# n = n // 10
# print(n%10)
# n = n // 10
# print(n%10)
# n = n // 10
# print(n)

# Here we know the digits are 3 
# when we dont know the number of digits taking as number


# n = int(input("Please tell your number: "))
# n = abs(n)  #abs - absolute values makes negative number to positive (for -ve values)
# while n > 0:
#   print(n%10)  # here we are accessing all the digits
#   n = n // 10 


# Sum of all the digits
# n = int(input("Please tell your number: "))
# n = abs(n)
# sum = 0
# while n > 0:
#   sum = sum + n%10
#   n = n // 10 
# print(f"sum: {sum}")

# ------------------------------------------------------------------------------------------
# print the number is reverse order

# n = int(input("Enter a number: "))
# a = 0
# while n > 0:
#   a= a*10+n%10
#   n = n // 10
# print(a)

# Palindrome
n = int(input("Enter a number: "))
dub = n
a = 0
while n > 0:
  a = a*10 + n%10
  n = n // 10

if dub == a:
  print("Palindrome")
else:
  print("Not Palindrome")

  # hackerrank
  # 