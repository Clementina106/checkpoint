def matrix_row_sum(matrix):
  rows = []
  for nums in matrix:
    total = 0
    for num in nums:
      total += num
    rows.append(total)
  return rows
rows = matrix_row_sum([[5, 5], [10, 20], [1, 2, 3], [4, 6]])
for index in range(len(rows)):
  print(f"Rows {index + 1} total: {rows[index]}") 
