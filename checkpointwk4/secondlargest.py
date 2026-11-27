def second_largest(numbers):
  largest = 0
  second_largest = 0
  for num in numbers:
    if num > largest:
      second_largest = largest
      largest = num
    elif num > second_largest and num != largest:
      second_largest = num
  return second_largest
numbers = [10, 5, 8, 20, 15]
print(second_largest(numbers))