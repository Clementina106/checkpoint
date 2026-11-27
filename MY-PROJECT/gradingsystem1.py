students = []
subjects = []
scores = []
while True:
  subject = input("Enter Subject: ")
  subjects.append(subject)
  reply = input("Do you want to add more subjects(y/n):")
  if reply.lower().strip() == "y":
    continue
  else:
    break

while True:
  name = input("Enter name: ")

  for i in subjects:
    score = int(input("Enter Score: "))

    subjects.append(subject)
    scores.append(score)

  average = round(sum(scores)/len(scores),2)

  if average  >= 70:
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

  student = {
  "name" : name,
  "subjects": subjects,
  "scores": scores,
  "average": average,
  "grade": grade
  }
  students.append(student)
  print(f"{name}-{subjects}-{scores}-{average}-{grade}")
  reply = input("Do you want to add students(y/n):")
  if reply.lower().strip() == "y":
    continue
  else:
    break

