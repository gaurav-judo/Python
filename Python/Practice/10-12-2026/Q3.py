# **Q1.Weekly Attendance Analysis**

# An institution records the attendance status of a student for **7 consecutive days**. The status is entered as P for Present and A for Absent.

# Write a program to determine the **total number of days the student was present and absent**.

present = 0
absent = 0
for i in range(1, 8):
  attendance = input(f" Day {i} attendance- (P/A): ").upper()

  if attendance == "P":
    present += 1
  elif attendance == "A":
    absent += 1
    
print(f"Number of days present is {present} and absent is {absent}")