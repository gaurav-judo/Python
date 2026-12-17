n = int(input("Enter a number: "))

sum = 0
for i in range(1, n//2+1):
  if n%i == 0:
    sum += i

print(f"sum is {sum}")