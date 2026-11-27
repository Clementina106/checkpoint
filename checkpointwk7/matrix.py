def row_and_columns(matrix):
  for i in range(len(matrix)):
    for j in range(i+1, len(matrix[0])):
      matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
  return matrix
print(row_and_columns([[1, 2],[5, 6]]))

# def sumation(n):
#   seq = [0, 1]
#   a = 0
#   b = 1
#   c = a+b
#   while n > 1:
#     seq.append(c)
#     a = b
#     b = c
#     c = a+b
#     n -=1
#   return seq
# print(str(sumation(8)).replace("[","").replace("]",""))