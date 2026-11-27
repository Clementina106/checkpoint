def name_sorting():
  students = {}
  alpha_names = []
  display = """
  WELCOME TO STUDENTS RECORDS
  Option Menu
  1. Add name and score
  2. Veiw records as inputed
  3. Veiw names alphabetically 
  """
  print(display)
  while True:
    try:
      user_input = int(input("Enter Option Menu: "))
    except:
      print("Enter a valid number")
    if user_input == 1:
      name = input("Enter name: ")
      score = int(input("Enter score: "))
      students[name] = score
      print(f"{name} and score: {score} has been added successfully")

    if user_input == 2:
      print(students)

    if user_input == 3:
      for keys in students:
        alpha_names.append(keys)
      for i in range(len(alpha_names)):
        for j in range(i+1, len(alpha_names)):
          if alpha_names[i] > alpha_names[j]:
            alpha_names[i], alpha_names[j] = alpha_names[j],alpha_names[i]
      print(alpha_names)
print(name_sorting()) 