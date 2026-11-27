def binary_search(number, target):
  left = 0
  right = len(number)-1
  mid = left + right//2
  for num in number:
    if mid == target:
      return mid
    elif mid > target:
      left = mid + 1
    else:
      right = mid - 1
  return -1
print(binary_search([1, 3, 3, 3, 5, 8], 3))