# Take an integer N as input and count how many numbers from 1 to N are divisible by 3.

n = int(input("Enter a number: "))

count = 0
for i in range(n):
  if i % 3 == 0:
    count += 1

print(f"count {count}")