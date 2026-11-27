def student_score_manager(students):
  display = """
  ===== STUDENT SCORE MANAGER =====
  Options
  1. Add student
  2. View students
  3. Remove student
  4. Calculate class average
  5. Quit
  """
  print(display)
  while True:
    user_input = input("Enter Options: ")
    if user_input == "1":
      name = input("Enter Student Name: ")
      if not name.strip():
        print("Enter a proper student name") 
      if name.isdigit():
        print("Enter a proper student name")
        continue
    
      try:
        score = int(input("Enter Student score: "))
        if 0 < score > 100:
          print("Enter score between 0 and 100")
      except ValueError:
        print("Enter a valid student score")
    students[name] = score
  
    if user_input == "2":
      if not students:
        print("No student info yet")
      for index, item in enumerate(students, start = 1):
        print(f"{index}. {item}")
    if user_input == "3":
      for index, item in enumerate(students, start =1):
        index = input("Enter name to be removed: ")
        students.pop(index)
        print(f"{index}. {item}")

def student_score_manager(students):
  students = {}
  display = """
  ===== STUDENT SCORE MANAGER =====
  Options
  1. Add student
  2. View students
  3. Remove student
  4. Calculate class average
  5. Quit
  """
  print(display)
  while True:
    user_input = input("Enter Options: ")
    try:
      if user_input == "1":
        name = input("Enter Student Name: ")
        if not name.strip():
          print("Enter a proper student name") 
          continue
        if name.isdigit():
          print("Enter a proper student name")
          continue
    except ValueError:
      print()
    
      try:
        score = int(input("Enter Student score: "))
        if 0 < score > 100:
          print("Enter score between 0 and 100")
      except ValueError:
        print("Enter a valid student score")
    students[name] = score
  
    if user_input == "2":
      if not students:
        print("No student info yet")
      for index, item in enumerate(students, start = 1):
        print(f"{index}. {item}")
    if user_input == "3":
      for index, item in enumerate(students, start =1):
        index = input("Enter name to be removed: ")
        students.pop(index)
        print(f"{index}. {item}")

student_score_manager({})
      

      
