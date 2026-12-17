# for prime number to check uske liye factor hum 1 and n ke beech ke number ko dekhenge - (1 and n toh factor hoga hi for any number n ) so we will check for (2 to n-1 check krne ki jagah) 
# factor for any number the maximum factor can its half so we will check till half for any number n - so loop hum half tk chalayenge 

# Approach 2

# n = int(input("Please tell  your number: "))

# for i in range(2,n//2+1):
#   if n%i == 0:
#     print("Your number is composite ")
#     break
# else:
#   print("your number is prime")


# HCF of 2 numbers 

# isme apan do number lenge and for the solution nd 
# --> do number m se greater number dekhenge for (smallest number pr loop chaleyenge  )
# --> nd loop ulta chalayenge taki vo piche se number check kre

# a = int(input("Please tell your first number: "))
# b = int(input("Pleae tell your second number: "))

# if a > b:
  # for i in range(b,0,-1):  
#     if a%i == 0 and b%i == 0:
#       print(f"HCF is {i}")
#       break
# else:
#   for i in range(a,0,-1):
#     if a%i == 0 and b%i == 0:
#       print(f"HCF is {i}")
#       break

# LCM of 2 numbers:  

a = int(input("please tell your first number: "))
b = int(input("please tell your second number: "))

if a > b: 
  for i in range(1,a+1):
    if a*i % b == 0:
      print(f"LCM is {a*i}")
      break
else: 
  for i in range(1, b+1):
    if b*i % a == 0:
      print(f"LCM is {b*i}")
      break