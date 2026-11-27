manager = []
display = """
Menu List
1. Add student
2. View students
3. Remove student
4. Calculate class average
5. Quit
"""
print(display)
while True:
  user_input = input("Enter Menu List: ")
  if user_input not in ["1","2","3","4","5"]:
    print("Enter valid number")

  if user_input == "1":
    add = input("Enter Student name: ")
    manager.append(add)
    print("Successfully added")
  elif user_input == "2":
    if not manager:
      print("No item yet")
    for index, item in enumerate(manager, start = 1):
      print(f"{index}. {item}")