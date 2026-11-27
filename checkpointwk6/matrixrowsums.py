def matrix_row_sums(matrix):
  totals = []
  averages = []
  column_totals = []
  for row in matrix:
    total = 0
    average = 0
    for num in row:
      total += num
      average = total/len(row)
    totals.append(total)
    averages.append(average)
  for column_index in range(len(matrix[0])):
    total = 0
    for row_index in range(len(matrix)):
      total += matrix[row_index][column_index]
    column_totals.append(total)  
  return f"Row 1: total: {totals[0]} | Row 1 average: {averages[0]}\nRow 2: total: {totals[1]} | Row 2 average: {averages[1]}\nRow 3: total: {totals[2]} | Row 3 average: {averages[2]}\n{column_totals}\n\nColumn 1 total: {column_totals[0]}\nColumn 2 total: {column_totals[1]}\nColumn 3 total: {column_totals[2]}"
print(matrix_row_sums([[2, 4, 6], [1, 3, 5], [10, 20, 30]]))


