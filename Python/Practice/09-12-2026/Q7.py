# Take an integer N as input and check whether it is a perfect number.
# ----> A perfect number is a number whose proper factors add up to the number itself.

n = int(input("Enter a number: "))

sum = 0
for i in range(1, n//2+1):
  if n%i == 0:
    sum += i

if sum == n:
  print("It is perfect number")
else: 
  print("It is not perfect number")


