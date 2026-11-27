def balanced_parenthesis(equation):
  count = 0
  for char in equation:
    if char == "(" or char == "[" or char == "{":
      count += 1
    if char == ")" or char == "]" or char == "}":
      count -= 1
  if count < 0:
    return "Not balanced"
  else:
      if count == 0:
        return "Balanced"
      else:
        if count > 0:
          return "Not balanced"

print(balanced_parenthesis("[(a + b) * {c - d}]"))