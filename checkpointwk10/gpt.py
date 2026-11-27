# def second_most_frequent(numbers):
#   largest_freq = 0
#   largest_num = 0
#   second_largest = 0
#   second_largest_num = 0
#   for num in numbers:
#     frequent = 0
#     for other in numbers:
#       if num == other:
#         frequent += 1
  
#       if frequent > largest_freq:
#         largest_freq = frequent
  
#       if frequent > second_largest and frequent != largest_freq:
#         second_largest = frequent
#   return f"{largest_freq} ---- {second_largest}"
# print(second_most_frequent([4, 2, 7, 4, 9, 2, 4, 7, 7, 7, 9, 2,8]))

# def second_most_frequent(numbers):
#   dic = {}
#   for num in numbers:
#     if num in dic:
#       dic[num] += 1
#     else:
#       dic[num] = 1
#     largest = 0
#     second_largest = 0
#   for key, value in dic.items():
#     if value > largest:
#       largest = value
#   for key, value in dic.items():
#     if value > second_largest and value != largest:
#       second_largest = value
#   for key, value in dic.items():
#     if value == second_largest:
#       return f"{key}\n{dic}"
# print(second_most_frequent([4, 2, 7, 4, 9, 2, 4, 7, 7, 7, 9, 2])) 

# def find(number):
#   res = set(range(1, number[-1]))
#   for i in range(len(res)):
#     if i in number:
#       res.remove(i)
#   return res
# print(find([1,4,8]))

# def unique_numbers(numbers):
#   dic = {}
#   res = []
#   for num in numbers:
#     if num in dic:
#       dic[num] += 1
#     else:
#       dic[num] = 1
#   for key, value in dic.items():
#     if value > 1:
#       res.append(key)
#   return res
# print(unique_numbers([1,1,4,8,8,7,5,1,4]))


# check if the boy can be created from the gir

smoothie = ["orange", "banana", "tomato"]
fruits = [
    "apple",
    "avocado",
    "banana",
    "blackberry",
    "blueberry",
    "cantaloupe",
    "cherry",
    "coconut",
    "cranberry",
    "date",
    "dragonfruit",
    "fig",
    "grape",
    "grapefruit",
    "guava",
    "kiwi",
    "lemon",
    "lime",
    "mango",
    "orange",
    "papaya",
    "peach",
    "pear",
    "persimmon",
    "pineapple",
    "plum",
    "raspberry",
    "strawberry",
    "tangerine",
    "watermelon",
]
def natural_drink():
  for char in smoothie:
    if char not in fruits:
      return False
    else:
      return True
print(natural_drink())


# def missing_numbers(numbers):
#   res = []
#   for i in range(len(numbers) - 1):
#     ist = numbers[i]
#     next = numbers[i+1]
#     if next - ist != 1:
#       res.append(ist+1)
#   return res
# print(missing_numbers([1,3,5,7]))

# def missing_numbers(numbers):
#   res = list(range(1, numbers[-1]))
#   for i in range(len(res)):
#     if i in numbers:
#       res.remove(i)
#   return res
# print(missing_numbers([1,4,7,9]))

