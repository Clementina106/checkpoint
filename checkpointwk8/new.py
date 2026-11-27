# def run_length(text):
#   dic = {}
#   result = ""
#   for char in text:
#     if char in dic:
#       dic[char] = dic[char] + 1
#     else:
#       dic[char] = 1
#   for key, value in dic.items():
#     result += str(key)+ str(value)
#   return result 
# print(run_length("aaabbca"))

# def run_length(text):
#   result = ""
#   temp = text[0]
#   count = 0
#   for char in text:
#     if char != temp:
#       result += temp + str(count)
#       temp = char
#       count = 1
#     else:
#       count += 1
#   result += temp + str(count)
#   return result
# print(run_length("aaabbc"))

# def run_length(text):
#   result = ""
#   temp = text[0]
#   count = 0
#   i = 0
#   while i < len(text):
#     if text[i] != temp:
#       result += temp + str(count)
#       temp = text[i]
#       count = 1
#     else:
#       count += 1
#     i += 1
#   result += temp + str(count)
#   return result
# print(run_length("a12b1"))

# def run_length(text):
#   result = ""
#   temp = ""
#   for char in text:
#     if char.isdigit():
#       result += (temp*int(char))
#     temp = char
#   return result
# print(run_length("a12b1"))

def pascal_triangle(n):
  triangle = []
  for i in range(n):
    row = []
    for j in range(i+1):
      if j == 0 or j == i:
        row.append(1)
      else:
        number = triangle[i-1][j-1]+triangle[i-1][j]
        row.append(number)
    triangle.append(row)
  return triangle
n=5
result = pascal_triangle(5)
for row in result:
  print(" "*(n-len(row)), end="")
  for number in row:
    print(number, end="")
  print()
