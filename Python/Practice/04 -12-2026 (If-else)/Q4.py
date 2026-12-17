# Problem 4: Movie Ticket Price

# Take the age and the day of the week from the user.

# | Age          | Price       |
# |--------------|-------------|
# | Below 5      | Free        |
# | 5 to 59      | ₹200        |
# | 60 and above | ₹100        |
# | Negative     | Invalid age |

# Extra rule:
# On Tuesday, give a ₹50 discount to everyone who pays.
# The price never goes below ₹0.

# IMP points:
# - .lower() makes "Tuesday", "TUESDAY" and "tuesday" all work.
# - The discount applies only when price > 0, so a free ticket
#   never becomes negative.
# - `elif age < 60` is enough, because a student who reaches that
#   line is already 5 or older.

# Test with:
# age 4  Tuesday  -> ₹0
# age 5  Monday   -> ₹200
# age 59 Tuesday  -> ₹150
# age 60 Tuesday  -> ₹50
# age -3          -> Invalid

age = int(input("Enter your age: "))
day = input("Enter the day of the week: ").lower()

if age < 0:
  print("Invalid age")
else: 
  if age < 5:
    price = 0
  elif age < 60:
    price = 200
  else:
    price = 100

  if day == "tuesday" and price > 0:
    price = price - 50
  print("Ticket price:- ", price)