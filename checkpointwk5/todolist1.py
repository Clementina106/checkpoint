task = []
display = """
Here we help you plan your day and help you acheive alot
Menu List
1. Add
2. Veiw
3. Remove
4. Quit
"""
print(display)
while True:
  user_input = input("Enter Menu List: ")
  if user_input not in ["1","2","3","4"]:
    print("Enter a valid number")
    continue
  
  if user_input == "1":
    add = input("Enter task: ")
    print("Task added succefully")
    task.append(add)

  elif user_input == "2":
    if not task:
      print("You haven't entered any task ")
    else:
      for index, item in enumerate(task, start=1):
        print(f"{index}. {item}")

  elif user_input == "3":
      if not task:
        print("There's nothing to remove, you haven't added anything yet")
      else:
        for index, item in enumerate(task, start = 1):
          print(f"{index}. {item}")
      try:
        user_number = int(input("Enter number to be removed: "))
        if 1 <= user_number <= len(task):
          removed = task.pop(user_number-1)
          print(f"{removed.upper()} has been successfully removed")
        else:
          print("Invalid task number")
      except ValueError:
        print("Invalid number")
  elif user_input == "4":
    print("Nice doing this with you")
    break
  