# def list_analyser(numbers):
#   largest = numbers[0]
#   smallest = numbers[0]
#   total = 0
#   count = 0
#   for  num in numbers:
#     total += num
#     if num > largest:
#       largest = num
#       index_largest = numbers.index(largest)
#     if num < smallest:
#       smallest = num
#       smallest_index = numbers.index(smallest)
#   average = round(total / len(numbers), 2)
#   for num in numbers:
#     if num > average:
#       count += 1
#   return f"Largest: {largest} (at index {index_largest})\nSmallest: {smallest} (at index {smallest_index})\nTotal: {total}\nAverage: {average}\nNumbers above average: {count}"
# print(list_analyser([12, 5, 27, 8, 14, 27, 3]))  
  
# def linear_search(numbers, target):
#   targeted_index = []
#   count = 0
#   for index, num in enumerate(numbers):
#     if num == target:
#       targeted_index.append(index)
#   for num in targeted_index:
#     count += 1
#   first = targeted_index[0]
#   last = targeted_index[-1]
#   return f"found at indices: {targeted_index}\n{count}\nFirst: {first}\nlast: {last}"
# print(linear_search([14, 7, 22, 9, 7, 31, 7, 5], 7))

# def matrix_row_sums(matrix):
#   totals = []
#   averages = []
#   for row in matrix:
#     total = 0
#     average = 0
#     for num in row:
#       total += num
#       average = total/len(row)
#     averages.append(average)
#     totals.append(total)
#   row1 = totals[0]
#   row2 = totals[1]
#   row3 = totals[2]
#   for colunm in len(matrix):
#   return f"row 1 total: {row1}\nrow 2 total: {row2}\nrow 3 total: {row3}\n{averages}"
# print(matrix_row_sums([[2, 4, 6], [1, 3, 5], [10, 20, 30]]))

# def matrix_analyser(matrix):
#   for index, row in enumerate(matrix):
#     total = 0
#     for num in row:
#       total += num
#     average = total/len(row)
#     print(f"Row {index + 1} total: {total} | Row {index + 1} average: {average}")
#   for col_index in range(len(matrix[0])):
#     column_total = 0
#     for row_index in range(len(matrix)):
#       column_total += matrix[row_index][col_index]
#     print(f"Column {col_index + 1} total: {column_total}")
# print(matrix_analyser([[2, 4, 6], [1, 3, 5], [10, 20, 30,], [78,90,63]]))

def matrix_statistics_plus(matrix):
  for index, row in enumerate(matrix):
    total = 0
    for num in row:
      total += num
      average = round(total /len(matrix), 2)
    print(f"Row {index + 1}: {total} | row {index + 1} average: {average}")
  for column_index
matrix_statistics_plus([[4, 8, 2],[10, 3, 6],[7, 15, 1]])