
def pascal_triangle(n):
  triangle = []
  for i in range(n):
    row = []
    for j in range(i + 1):
      if j == 0 or j == i:
        row.append(1)
      else:
        number = triangle[i-1][j-1]+triangle[i-1][j]
        row.append(number)
    triangle.append(row)
  return triangle
n = 5
result = pascal_triangle(5)
for row in result:
  print(" "*(n-len(row)), end = " ")
  for number in row:
    print(number, end = " ")
  print()