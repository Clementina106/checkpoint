subject = []

name = input("Enter name: ")
subject1 = input("Enter subject: ")
score1 = int(input("Enter score: "))
subject2 = input("Enter subject: ")
score2 = int(input("Enter score: "))
subject3 = input("Enter subject: ")
score3 = int(input("Enter score: "))
subject4 = input("Enter subject: ")
score4 = int(input("Enter score: "))

average = round((score1 + score2 + score3 + score4)/ 4, 2)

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

print(f"{name}-{subject1}[{score1}]-{subject2}[{score2}]-{subject3}[{score3}]-{subject4}[{score4}]\nAverage:{average}--{grade}")
