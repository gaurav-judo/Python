# Take an integer N as input and calculate the sum of all even numbers from 1 to N.

n = int(input("Enter a number: "))

sum = 0
for i in range(1, n+1):
  if i % 2 == 0:
    sum += i

print(sum)