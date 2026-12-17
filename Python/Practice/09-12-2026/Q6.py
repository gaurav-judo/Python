  # Take N numbers as input. Calculate their average.

n = int(input("Enter a number: "))

total_sum = 0
for i in range(n):
  num = int(input("Enter your numbers: "))
  total_sum += num 

average = total_sum/n

print(f"the sum is {sum}")
print(f"The average of number is {average}")

