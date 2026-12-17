hours = int(input("Enter time in hours: "))

if hours < 0 or hours > 23:
  print("Invalid hours! Enter valid input 0-23")
elif hours >= 5 and hours <=11:
  print("Good Morning")
elif hours >= 12 and hours <= 16:
  print("Good Afternoon")
elif hours >= 17 and hours <=20:
  print("Good Evening")
else:
  print("Good Night")