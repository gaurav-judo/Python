# Find the Smallest Number
# Take N numbers as input and determine the smallest number among them.

n = int(input("Enter a number: "))

smallest = float("inf")  # inf is infinte value 
for i in range(n):
  num = int(input("Enter your numbers: "))
  if num < smallest:
    smallest = num
print(f"Smallest number is {smallest}")