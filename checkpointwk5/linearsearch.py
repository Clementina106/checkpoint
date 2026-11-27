def linear_search(numbers, target):
  for index, num in enumerate(numbers):
    if num == target:
      return f"Found at index {index}"
  return "Target not found"
print(linear_search([14, 7, 22, 9, 7, 31], 22))
    