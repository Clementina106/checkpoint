def smallest_largest_average(numbers):
  largest = numbers[0]
  smallest = numbers[0]
  total = 0
  for num in numbers:
    total += num
    if num > largest:
      largest = num
    elif num < smallest:
      smallest = num
  Average = round(total/len(numbers), 2)
  return f"({smallest},{largest},{Average})"
print(smallest_largest_average([4, 9, 2, 7]))