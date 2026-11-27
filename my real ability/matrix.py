# def matrix_row_sum(matrix):
#  return len(matrix),len(matrix[0])
# print(matrix_row_sum([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20],[21,22,23,24,25]]))

def multiplication(matrix):
  for i in range(len(matrix)):
    for j in range(i+1, len(matrix[i])):
      matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
  for i in range(len(matrix)):
    for j in range(len(matrix[i])//2):
       matrix[i][j],matrix[i][j-1] = matrix[i][j-1],matrix[i][j]
  return matrix
print(multiplication([ [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9]
]))