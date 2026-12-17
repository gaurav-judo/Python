# **Q2. Product Quality Inspection**

# A factory inspects **10 products**. For each product, enter 1 if it passes inspection and 0 if it fails.

# Determine the **number of products that passed and failed** the inspection.

n = int(input("Enter total number of products: "))

passes = 0
fails = 0

for i in range(1, n+1):
  inspection = int(input(f"Enter product {i} inspection (0/1): "))
  if inspection == 1:
    passes += 1
  elif inspection == 0:
    fails += 1

print(f"no. of products passes in inspection is {passes} and fails in inspection is {fails}")