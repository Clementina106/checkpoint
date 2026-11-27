def list_analyser(numbers):
  total = 0
  largest = numbers[0]
  smallest = numbers[0]

  for num in numbers:
    total += num
  average = total/len(numbers)
  for num in numbers:
    if num > largest:
      largest = num 
    elif num < smallest:
      smallest = num
  return f"Largest: {largest}\nSmallest: {smallest}\n Total: {total}\nAverage: {average}"
print(list_analyser([12, 5, 27, 8, 14]))