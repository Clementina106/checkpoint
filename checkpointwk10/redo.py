# def print_numbers(n):
#   if n == 1:
#     return 1
#   print(n)
#   return print_numbers(n-1)
# print(print_numbers(5))

# def sum_numbers(n):
#   if n == 1:
#     return 1
#   return n + sum_numbers(n-1)
# print(sum_numbers(5))

# def reverse(n):
#   if n == "":
#     return ""
#   return reverse(n[1:]) + n[0]
# print(reverse("moses"))

# def ascending(n):
#   if n == 1:
#     print(n)
#     return 
#   ascending(n-1)
#   print(n)
# (ascending(5))

# def reverse_list(n):
#   if len(n) <= 1:
#     return n
#   first = n.pop(0)
#   reverse_list(n)
#   n.append(first)

# n = [1, 2, 3, 4, 5]
# reverse_list(n)
# print(n)

# def recursive_list_sum(n):
#   if len(n) == 1:
#     return n[0]
#   return n[0] + recursive_list_sum (n[1:])
# print(recursive_list_sum([2,4,6,8]))

# def largest(n):
#   if len(n) == 1:
#     return n[0]
#   largest_num = largest(n[1:])
#   if n[0] > largest_num:
#     return n[0]
#   return largest_num
# print(largest([4, 9, 2, 15, 7]))

# def count_elements(n):
#   if len(n) == 1:
#     return 1
#   return 1 + count_elements(n[1:])
# print(count_elements([2, 4, 6, 8, 10]))

# def find_smallest(n):
#   if len(n) == 1:
#     return n[0]
#   smallest = find_smallest(n[1:])
#   if n[0] < smallest:
#     return n[0]
#   return smallest
# print(find_smallest([12, 0, 27, 3, -4]))

# def  count_occurences(n, target):
#   if len(n) == 0:
#     return 0
#   if n[0] == target:
#     return 1 + count_occurences(n[1:], target)
#   return count_occurences(n[1:], target)
# print(count_occurences([2, 4, 2, 2, 2, 8], 2))

def ana:
