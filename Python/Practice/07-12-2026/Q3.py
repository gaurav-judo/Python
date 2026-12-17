# Take an integer N as input and print all even numbers from 1 to N.

num = int(input("Enter a number: "))

for i in range(2, num+1, 2):
  print(i)