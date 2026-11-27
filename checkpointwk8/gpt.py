from random import randint

def guessing_game():
  while True:
    attempts = 0
    random_guess = randint(1,10)

    while True:
      try:
        guess = int(input("Enter guess: "))
        attempts += 1
      except ValueError:
        print("Enter a valid number")
        continue
      if guess > random_guess:
        print("Too high")
      elif guess < random_guess:
        print("Too low")
      else:
        print(f"Correct! You win!\nAttempts: {attempts}")
        break
      if attempts >= 5:
        print("Game over! you've run out of attempts")
        break

    while True:  
      user_input = input("Would you like to play again?(yes/no): ").lower() 
      if user_input == "yes":
        break
      elif user_input == "no":
        print("Thanks for playing")
        return
      else:
        print("Enter either (yes/no)")
guessing_game()


    
# def random_names():
#   converted_names = []
#   import random
#   names = ["Constance", "Daniel", "Remi", "Basirat", "Rukayat"]
#   for name in names:
#     name = name.lower()
#     converted_names.append(name)
#   shuffle = random.choice(converted_names)
#   while True:
#     guess = input("Enter name: ").lower()
#     if not guess in converted_names:
#       print("Name not in list, make another guess")
#       continue 
#     if guess != shuffle:
#       print("Replay")
#     else:
#        print("Right guess")
#        break
# random_names()