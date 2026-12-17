# Q2. Find the Largest Among N Numbers
# Take N numbers as input and determine the largest number among them.

n = int(input('Enter your number'))
largest = 0
for i in range(n):
  num = int(input('Enter your numbers'))   
  if num > largest:
    largest = num
print(largest)
