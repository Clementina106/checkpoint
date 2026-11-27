def linear_search(numbers,target):
  target_indices = []
  count = 0
  for index, num in enumerate(numbers):
    if num == target:
      target_indices.append(index)
  for num in target_indices:
    count += 1
    first = target_indices[0]
    last = target_indices[-1]
  return f"Found at indices: {target_indices}| Count: {count}| Firts: {first}| Last: {last}"
print(linear_search([14, 7, 22, 9, 7, 31, 7, 5],7))