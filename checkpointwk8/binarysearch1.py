def binary_search(number, target):
  left = 0
  right = len(number)-1
  result = -1
  comparism = 0
  while left <= right:
    mid = (left + right) // 2
    comparism += 1
    if number[mid] == target:
      result = mid
      right = mid -1
      
    else:
      comparism += 1
      if number[mid] > target:
        right = mid -1

      else:
        left = mid + 1
  return result, comparism
print(binary_search([1, 3, 3, 3, 5, 8], 7))


