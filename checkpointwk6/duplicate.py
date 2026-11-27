# def duplicate(numbers):
#   sort = {}
#   duplicate = []
#   for num in numbers:
#     if num in sort:
#       sort[num] = sort[num] + 1
#     else:
#       sort[num] = 1
#   for keys,values in sort.items():
#     if values >= 2:
#       duplicate.append(keys)
#   return duplicate
# print(duplicate([1, 2, 3, 4]))

def duplicate(numbers):
  count = 0
  sort = []
  duplicate = []
  for num in numbers:
    if num in sort:
      if not num in duplicate:
        duplicate.append(num)
    else:
      sort.append(num)
  return duplicate
print(duplicate([1, 2, 3, 2, 4, 5, 1] ))