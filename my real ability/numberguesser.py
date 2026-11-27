def game():
  real_number = 0
  attempts = 0
  while True:
    guess = int(input("Enter guess: "))
    if guess > real_number:
      return("Too high")
    elif guess < real_number:
      return("Too low")
    else:
      attempts += 1
      return f"Correct! You win!\nYou got it in {attempts} attempts!"
      break