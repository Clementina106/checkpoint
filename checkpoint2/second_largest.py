def second_largest(number):
  largest = 0
  second = 0
  for num in number:
    if num > largest:
      second = largest
      largest = num
    elif num > second and num != largest:
      second = num
  return second

number = [1,2,7,8, 7, 9]
print(second_largest(number))
