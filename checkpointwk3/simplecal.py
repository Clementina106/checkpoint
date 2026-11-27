total = 0.0
history = []

while True:
  prev = total
  operator = input("Enter (*, +, -, /), undo, exit: ").strip().lower()
  if operator == "undo":
      if history:
        total = history.pop()
        print(f"Result: {total}")
        continue
      else:
        print("nothing to undo")
        continue
  elif operator == "exit":
    break
  number = float(input("Enter number: "))
  if operator == "+":
    total += number
  elif operator == "-":
    total -= number
  elif operator == "/":
    if number == 0:
      print("cannot be divided")
      continue
    else:
      total /= number
  elif operator == "*":
    total *= number
  else:
    print("Invalid Operator")


  print(f"Result: {total}")
  history.append(prev)


  