
def simple_calculator():
  result = ""
  a = int(input("Enter First Number: "))
  b = (input("Enter Operator: "))
  c = int(input("Enter Second Number: "))
  if b == "+":
    result = a+c
  elif b == "-":
    result = a-c
  elif b == "*":
    result = a*c
  elif b == "/": 
    if c == 0:
      return "Cannot be divided by zero"
    else:
      result = a/c
  else:
    return "Invalid Operator"
  return f"{a} {b} {c} = {result}"
print(simple_calculator())
