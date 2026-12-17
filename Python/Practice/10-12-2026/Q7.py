# **Q5. Attendance Eligibility**

# A student has **10 classes**. For every class, enter P for Present and A for Absent.

# Calculate the student’s **attendance percentage** and display whether the student has **75% or more attendance**.

present = 0
absent = 0

for i in range(1,11):
  attendance = input(f"Enter Day {i} attendance - (P/A): ").upper()
  if attendance == "P":
    present += 1
  elif attendance == "A":
    absent += 1

attendance_percentage = (present/10)*100
if attendance_percentage >= 75:
  print(f"{attendance_percentage}% attendance")
else:
  print(f"{attendance_percentage}% Short attendance")