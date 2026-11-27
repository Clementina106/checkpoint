# def library(books):
#   shelf = {}
#   arranged = []
#   for title in books:
#     if title in shelf:
#       shelf[title] = shelf[title] + 1
#     else:
#       shelf[title] = 1
#   for key in shelf:
#     arranged.append(key)
#   for i in range(len(arranged)):
#     for j in range(i+1, len(arranged)):
#       if arranged[i] > arranged[j]:
#         arranged[i], arranged[j] = arranged[j],arranged[i]
#   return arranged
# print(library(["aza","ama", "ade", "awe", "ade", "ada"]))

def library(library):
  shelf = []
  for books in library:
    shelf.append(books)
  for i in range(len(shelf)):
    for j in range(i+1, len(shelf)):
      if shelf[i] > shelf[j]:
        shelf[i], shelf[j] = shelf[j], shelf[i]
  return shelf
print(library(["aza","ama", "ade", "awe", "ade", "ada"]))


