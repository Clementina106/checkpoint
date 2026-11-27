def friendship_to_besties():
  parameters = {
    "Trust" : ["Can you trust this person?" ,0],
    "Honesty": ["Are they truthful and transparent?",0],
    "Respect": ["Do they respect your opinions and differences?",0],
    "Communication": ["Can you communicate openly without fear?",0],
    "Consistency": ["Are their actions consistent with their words?",0],
    "Emotional Support": ["Are their actions consistent with their words?",0],
    "Boundaries": ["Do they respect your personal boundaries?",0],
    "Accountability": ["Can they admit their mistakes and apologise?",0],
    "Mutual Effort": ["Do both people contribute to maintaining the friendship?",0],
    "Conflict Resolution": ["Can disagreements be resolved maturely?",0]
  }
  total_score = 0
  
  for parameter in parameters:
    while True:
      try:
        score = int(input(f"Rate {parameter} _ {parameters[parameter][0]} (0-10): "))
        if 0 <= score <= 10:
          parameters[parameter][-1] = score
          total_score += score
          break

        else:
          print("Score must be between 0 and 10.")

      except ValueError:
        print("Please enter a valid number.")
  
  print(f"Total Score: {total_score}/100")
  
  for parameter, score in parameters.items():
    if total_score <= 40:
      result = "PROCEED WITH CAUTION"

    elif total_score <= 70:
      result = "SAFE TO PROCEED"

    else:
      result = "GREAT CHOICE"

  print(f"Final Evaluation: {result}")

friendship_to_besties()

# Trust	- `Can you trust this person?`
# Honesty -	Are they truthful and transparent?
# Respect -	Do they respect your opinions and differences?
# Communication -	Can you communicate openly without fear?
# Consistency	- Are their actions consistent with their words?
# Emotional - Support	Are they supportive when you face difficulties?
# Boundaries -	Do they respect your personal boundaries?
# Accountability -	Can they admit their mistakes and apologise?
# Mutual Effort -	Do both people contribute to maintaining the friendship?
# Conflict Resolution	- Can disagreements be resolved maturely?