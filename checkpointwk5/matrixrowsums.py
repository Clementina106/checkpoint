def matrix_row_sums(numbers):
  rows = []
  for nums in numbers:
    total = 0
    for num in nums:
      total += num
    rows.append(total)
  return rows
rows = matrix_row_sums([[2, 4, 6], [1, 3, 5], [10, 20, 30]])
for index in range(len(rows)):
  print(f"Row {index+1} total : {rows[index]}")