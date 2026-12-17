# Take an integer N as input and print the square of each number from 1 to N.

n = int(input("enter a number: "))

for i in range(1, n+1):
  square = i ** 2
  print(square)