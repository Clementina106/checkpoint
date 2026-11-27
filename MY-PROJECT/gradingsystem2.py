students = {}

info = """
Options:
1. Fill in students grades
2. Check students grades
3. Exit
"""
while True:
  print(info)

  user_input = input("Enter Options: ")

  match user_input:
    case "1": 
      while True:
        subjects = ["Maths", "English", "Biology", "Economics", "Lang"]
        scores = []

        name = (input("Enter name: "))
        scores.append(int(input("Enter Maths Score: ")))
        scores.append(int(input("Enter English Score: ")))
        scores.append(int(input("Enter Biology Score: ")))
        scores.append(int(input("Enter Economics Score: ")))
        scores.append(int(input("Enter Lang Score: ")))

        reply = input("Do you wnat to add more subject(y/n): ")
        if reply.lower().strip() == "y":

          for i in range(1):
            subject = input("Enter Subject: ")
            score = int(input("Enter score: "))

            subjects.append(subject)
            scores.append(score)

        average = round(sum(scores)/len(scores), 2)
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

        students[name] = {
          "subjects": subjects,
          "scores": scores,
          "average": average,
          "grade": grade
        }

        print(f"""{name.upper()}
        {[f"{subjects[x]} : {scores[x]}"for x in range(len(scores))]}-
        {average}-{grade}""")

        reply = input("Would you like to add more students (y/n): ")
        if reply.lower().strip() == "y":
          continue
        else:
          break
            
    case "2":
      for name in students:
          print(f"""
      {name.upper()}
      {[f"{students[name]['subjects'][x]} : {students[name]['scores'][x]}" for x in range(len(students[name]['scores']))]}
      {students[name]['average']} - {students[name]['grade']}
      """)

    case "3":
        exit()
