# **Q3. Monthly Savings Analysis**

# A person records the amount saved on **7 different days**.

# Write a program to calculate the **total savings** and determine how many days the savings were **greater than ₹500**.
total_saving = 0
day = 0
for i in range(1,8):
  saving = int(input(f"Enter your day {i} saving: "))
  total_saving += saving

  if saving >= 500:
    day += 1

print(f"Total saving: {total_saving}")
print(f"No. of days savings were greater than 500: {day}")