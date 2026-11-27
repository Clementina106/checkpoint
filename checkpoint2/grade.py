students = [
  ["Samuel", 80, 75, 90],
  ["David", 55, 60, 50]
]

for student in students:
  name, score1, score2, score3 = student
  average = round((score1 + score2 + score3) / 3, 2)
  if average >= 70:
    grade = "A"
  elif average >= 60:
    grade = "B"
  elif average >= 50:
      grade = "C"
  elif average >= 45:
      grade = "D"
  elif average >= 40:
      grade = "E"
  else: 
     grade = "F"

  print(f"{name} - Average: {average} - Grade: {grade}")