# Take an integer N as input and calculate the sum of cubes of numbers from 1 to N.

n = int(input("Enter a number: "))

sum = 0
for i in range(1, n+1):
  cube = i ** 3
  sum += cube
  
print(sum)