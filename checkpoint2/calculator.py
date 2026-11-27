res = ""
a = int(input("Input: "))
operator = input("Operator: ")
b = int(input("Input: "))

if operator == "+":
  res = a+b
elif operator == "-":
  res = a-b
elif operator == "*":
  res = a*b
elif operator == "/":
  if b == 0:
    res = "Cannot be divide by Zero"
  else:
    res = a / b
else:
  res = "invalid operator"

print(f"Input: {a} | Operator: {operator} | input: {b} -- Output: {res}")