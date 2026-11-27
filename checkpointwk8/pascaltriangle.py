def pascal_triangle(n):
  triange = []
  for i in range(n):
    row = []
    for j in range(i+1):
      if j == 0 or j == i:
        row.append(1)
      else:
        number = triange[i-1][j-1]+triange[i-1][j]
        row.append(number)
    triange.append(row)
  return triange
n = 5
result = pascal_triangle(n)
for row in result:
  print(" "*(n-len(row)), end = "")
  for number in row:
    print(number, end=" ")
  print()
