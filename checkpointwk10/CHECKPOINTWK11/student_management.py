def get_valid_name(prompt):
  while True:
    spelling = input(prompt)
    if spelling.replace(" ", "").isalpha():
      return spelling
    print("Enter correct spelling\n")

def get_valid_number(prompt1):
  while True:
    number = input(prompt1)
    if number.isdigit():
      return int(number)
    print("Enter number")

def student_management():
  display = """
  WELCOME TO CLEMZY ACADEMY
  OPTIONS
  1. ADD STUDENT
  2. REMOVE STUDENT
  3. VEIW STUDENTS
  4. CALCULATE CLASS AVERAGE
  5. FIND STUDENT GRADE
  6. VIEW STUDENTS GRADE
  7. EXIT
"""
  print(display)

  student_info = {}

  while True:
    user_input = input("\nEnter Option: ")

    if user_input == "1":
      name = get_valid_name("Enter Student Name: ").capitalize()
      maths_score = get_valid_number("Enter Math Score: ")
      english_score = get_valid_number("Enter English Score: ")
      biology_score = get_valid_number("Enter Biology Score: ")

      student_info[name] = {
        "math" : maths_score,
        "english" : english_score,
        "biology" : biology_score
      }

    elif user_input == "2":
      remove = input("Enter the name you want to remove: ").capitalize()
      if remove in student_info:
        student_info.pop(remove)
        print(f"{remove} info has successfully been removed")
      else:
        print(f"{remove} info has not been recorded")


    elif user_input == "3":
      if student_info == {}:
        print("Record list is empty")
      for key, value in student_info.items():
        print(key)
        print("Maths:", value["math"])
        print("English:", value["english"])
        print("Biology:", value["biology"])
        print("\n")

    elif user_input == "4":
      total = 0
      average = 0
      for key, value in student_info.items():
        total += value["math"]+value["english"]+value["biology"]
        average = total/len(student_info)
      print(f"Total: {total}\nAverage: {average}")
      print("\n")

    elif user_input == "5":
      if student_info == {}:
        print("Record list is empty")
        continue
      student = input("Enter student name: ").capitalize()
      for key, value in student_info.items():
        if student in student_info:
          individual_total = value["math"]+value["english"]+value["biology"]
        else:
          print(f"{student} record not found")

        if individual_total >= 70 :
          grade = "A"
        elif individual_total >= 60:
          grade = "B"
        elif individual_total >= 50:
          grade = "C"
        elif individual_total >= 40:
          grade = "D"
        else:
          grade = "F"
      print(f"{student}: Grade({grade})")
      print("\n")

    elif user_input == "6":
      for key, value in student_info.items():
        individual_total = value["math"]+value["english"]+value["biology"]
        if individual_total >= 70 :
          grade = "A"
        elif individual_total >= 60:
          grade = "B"
        elif individual_total >= 50:
          grade = "C"
        elif individual_total >= 40:
          grade = "D"
        else:
          grade = "F"
        student_info += {"name" : "grade"}
      print(student_info)
      
(student_management())

