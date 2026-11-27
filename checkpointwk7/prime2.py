# def spaces_capitalize(sentence):
#   capitalized = ""
#   spaceless = ""
#   for word in sentence.split():
#     word = word[0].upper() + word[1:].lower()
#     capitalized += word + " "
#     spaceless += word
#   return f"Capitalized: {capitalized}\nNo Spaces: {spaceless}"
# print(spaces_capitalize("hello WoRld FRom pythOn"))

# def anagram(input1, input2):
#   dic1 = {}
#   dic2 = {}
#   for char in input1.lower():
#     if char in dic1:
#       dic1[char] += dic1[char] + 1
#     else:
#       dic1[char] = 1
#   for char in input2.lower():
#     if char in dic2:
#       dic2[char] += dic2[char] + 1
#     else:
#       dic2[char] = 1
#   if dic1 == dic2:
#     return "Anagram"
#   return "Not an anagram"
# print(anagram("listen", "silenT"))

# def library(library):
#   shelf = []
#   for books in library:
#     shelf.append(books)
#   for i in range(len(shelf)):
#     for j in range(i+1, len(shelf)):
#       if shelf[i] > shelf[j]:
#         shelf[i],shelf[j] = shelf[j],shelf[i]
#   return shelf
# print(library(["aza", "ama", "ada", "aba"]))

# def decimal(n):
#   binary = ""
#   while n > 0:
#     reminder = n%2
#     binary = str(reminder)+binary
#     n = n//2
#   return binary
# print(decimal(25))

# def rotation(matrix):
#   for i in range(len(matrix)):
#     for j in range(i+1, len(matrix)):
#       matrix[i][j], matrix[j][i] == matrix[j][i], matrix[i][j]
#   for row in matrix:
#     left = 0
#     right = len(matrix)-1
#     if left < right:
#       row[left],row[right] = row[right],row[left]
#       left += 1
#       right -= 1    
#   return matrix
# print(rotation([[1, 2, 3],[4, 5, 6],[7, 8, 9]]))

def reverse(n):
  new = []
  for num in range(len(n)-1, -1,-1):
    new.append(n[num])
  return new
print(reverse([1,2,3,4,5]))