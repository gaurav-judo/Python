# Take input of total minutes and convert them into hours and remaining minutes

total_minutes = int(input("Enter total minutes: "))

hours = total_minutes // 60
remaining_minutes = total_minutes % 60
print(f"{hours} hours {remaining_minutes} minutes")