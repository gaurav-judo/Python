name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
  print(f"Hello {name}, You are a valid")
else:
  year = 18 - age
  print(f"Hello {name}, you can't cast the vote")
  print(f"you will be eligible after {year}years ")

