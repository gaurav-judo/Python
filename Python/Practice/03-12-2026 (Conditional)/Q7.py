year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
  print("A leap year") 
else:
  print("not a leap year")



# if year % 4 == 0:
#   print("Leap year")
# elif year % 100 == 0:
#   print("not a leap year")
# elif year % 400 == 0:
#   print("leap year")
