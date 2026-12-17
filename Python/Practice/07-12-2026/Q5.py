# Take an integer N as input and print its multiplication table from 1 to 10.

num = int(input("Enter a number: "))

for i in range(num, num*10+1, num):
  print(i)