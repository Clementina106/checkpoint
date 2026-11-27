def game():
  import random
  real_number = random.randint(1,5)
  attempts = 0
  while True:
    try:
      guess = int(input("Enter guess: "))
      attempts += 1
    except ValueError:
      print("Enter a valid number")
      continue
    if guess > real_number:
      print("Too high")
    elif guess < real_number:
      print("Too low")
    else:
      return f"Correct! You win!\nYou got it in {attempts} attempts!"
    if attempts == 5:
      return"Game Over, you've run out of attempts"    
print(game())