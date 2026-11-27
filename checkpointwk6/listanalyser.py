def list_analyser(numbers):
  largest = numbers[0]
  smallest = numbers[0]
  total = 0
  above_average = 0
  largest_index = 0
  smallest_index = 0
  for num in numbers:
    total += num
  average = round(total/len(numbers), 2)
  for num in numbers:
    if num > average:
      above_average += 1
  for index, num in enumerate(numbers):
    if num > largest:
      largest = num
      largest_index = index
  for index, num in enumerate(numbers):
    if num < smallest:
      smallest = num
      smallest_index = index
  return f"smallest: {smallest}(at index {smallest_index})\nlargest: {largest}(at index {largest_index})\nTotal: {total}\nAverage: {average}\nNumbers above average: {above_average}"
print(list_analyser( [12, 5, 27, 8, 14, 27, 3]))