def balanced_parenthesis(string):
  count = 0
  for char in string:
    if char == "(":
      count += 1
    elif char == ")":
      count -= 1
    if count < 0:
      return "Not balanced"
  if count == 0:
    return "Balanced"
  return "Not balanced"
    
