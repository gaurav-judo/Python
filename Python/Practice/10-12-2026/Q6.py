# **Q4. Electricity Consumption**

# A household records its electricity consumption for **7 days**.

# Write a program to calculate the **total units consumed** and count how many days the consumption was **more than 10 units**.

day = 0
total_units = 0
for i in range(1,8):
  units = int(input(f"Enter a units consumed on day {i}: "))
  total_units += units
  if units >= 10:
    day += 1

print(f"Total units consumed is {total_units}")
print(f"No. of days consumption was more than 10 units is {day}")
