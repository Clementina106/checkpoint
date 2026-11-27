task = []
display = """
Procastination is a theif of time.
Here is a Todo List that help you write down and be concious of what you ought to be doing. 

Menu List
1. Add
2. View tasks
3. Remove task
4. Quit
"""
print(display)
while True:
  user_input = int(input("Enter Menu List: "))
  print(user_input)
  match user_input:
    case 1:
      add = input("Add task: ")
      print("Task added successfully")
      task.append(add)
    case 2:
      for index, item in enumerate(task, start = 1):
        print(task)
    case 3:
      minus = int(input("Enter number: "))
      task.pop(minus)
    case 4:
      exit