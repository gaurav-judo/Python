# secret_number = 7

# guess_number = int(input("Enter a number: "))

# while guess_number != secret_number:
#     print("try again")
#     guess_number = int(input("Enter a number: "))

# print("Good! Secret number matched") 

# -----------------------------------------------------------------------------------

# import random

# secret = random.randint(0,100)
# attempts = 0
# guess = None

# print("Guess the number between 1 to 100")

# while guess != secret and attempts < 7:
#   guess = int(input("Enter your guessed number: "))
#   attempts += 1

#   if guess < secret:
#     print("Too low")
#   elif guess > secret:
#     print('Too high')
# print('Correct! you guessed')
# print(f"attempts: {attempts}")

# ------------------------------------------------------------------------------

# import random

# score = 0
# guess = input("Guess heads or tails (h/t): ").strip().lower()
# result = random.choice(["h", "t"])

# print(f"The coin landed on {result}.")
# if guess in ("h", "h") and result == "h" or guess in ("t", "t") and result == "t":
# 	score += 1
# 	print("Correct!")
# else:
# 	print("Wrong guess!")

# print(f"Score: {score}")

# import random

# score = 0
# guess = input("Enter your head or tail'(h/t): '")

# while guess == random.choice(['h','t']):
#   score += 1
#   print('Correct', score)
#   guess = input('Head or Tails? (h/t)')
# print('Wrong! game over', "final score", score )