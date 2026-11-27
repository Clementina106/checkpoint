def binary_search(nums, target):
  count = 0
  for index,num in enumerate(nums):
    count += 1
    if num == target:
      return f"({index},{count})"
    else:
      if not target in nums:
        return f"(-1, {count})"
print(binary_search([1, 3, 3, 3, 5, 8], 8))