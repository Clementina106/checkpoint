def analyse_number(number):
  largest = number[0]
  smallest = number[0]
  for num in number:
    if num > largest:
      largest = num
    elif num < smallest:
      smallest = num
  return f"largest, smallest"
print(analyse_number([12, 5, 8, 21, 4, 15, 8, 30]))