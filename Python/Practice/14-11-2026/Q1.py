# Print digit separately
 
# n = 451
# print(n%10)
# n = n // 10
# print(n%10)
# n = n // 10
# print(n%10)
# n = n // 10


n = int(input("Please tell your number: "))

while n > 0:
  print(n%10)
  n = n // 10

