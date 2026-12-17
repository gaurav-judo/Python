# Q1. Count Numbers Divisible by 3
# Take an integer N as input and count how many numbers from 1 to N are divisible by 3.

n = int(input("Enter a number: "))

count = 0
for i in range(1,n+1):
  if i%3 == 0:
    count += 1
    
print(f"total number divisible by 3:- {count}")

