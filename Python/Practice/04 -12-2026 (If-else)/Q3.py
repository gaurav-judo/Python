# Problem 3: Login Check

# The correct username is `admin` and the correct password is `1234`.

# | Input                            | Output           |
# |----------------------------------|------------------|
# | Both correct                     | Login successful |
# | Username correct, password wrong | Wrong password   |
# | Anything else                    | User not found   |            

# IMP point:
# This is a 7 IF. The password is checked only after the
# username is correct.

# Discussion question:
# Why do we not say "wrong username" when both are wrong?
# (Telling an attacker which part is wrong is a security risk.)

# Test with:
# admin / 1234
# admin / 0000
# root  / 1234
# root  / 0000

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
  if password == "1234":
    print("login successfully")
  else: 
    print("Wrong password")
else:
  print("User not found")
