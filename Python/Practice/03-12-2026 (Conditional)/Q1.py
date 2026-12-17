# take 3 int as input , check and print : all are equal, two are equal, none of are equal

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1 == num2 == num3:
  print("all are equal")
elif num1 == num2 != num3 or num1 != num2 == num3 or num1 == num3 != num2:
  print("two are equal")
else:
  print("none are equal")


# if a == b and b == c:
#   print("all are equal")
# elif a == b or b == c or c == a 