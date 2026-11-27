task = []
display = """
Procastination is a thief of time, take your life seriously
Menu:
1. Add
2. Veiw
3. Remove
4. Done
5. Quit
"""
print(display)
while True:
  user_input = input("Enter Menu Number: ")
  if user_input == "1":
    add = input("Add task: ")
    print("Task added")
    task.append(add)
  if user_input == "2":
    for index, char in enumerate(task, start=1):
      print(f"{index}. {char}")
  if user_input == "3":
    user = int(input("Enter number: "))
    if 1 <= user <= len(task):
      removed = task.pop(user-1)
      print(f"{removed} has been succefully removed")
    
    
