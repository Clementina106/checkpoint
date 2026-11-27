# def count_down(n):
#   if n == 0:
#     return
#   print(n)
#   count_down(n-1)
# (count_down(5))

# def reverse_stack(stack):
#   if len(stack) <= 1:
#     return stack
#   top = stack.pop(0)
#   reverse_stack(stack)
#   stack.append(top)
#   return stack
# print(reverse_stack([1,2,3,4,5]))

# def factorial(n):
#   if n == 1:
#     return 1
#   return n * factorial(n-1)
# print(factorial(5))

# def print_numbers(n):
#   if n == 0:
#     return
#   print (n)
#   print_numbers(n-1)

# print_numbers(5)

# def sum_numbers(n):
#   if n == 1:
#     return 1
#   return n + sum_numbers(n-1)
# print(sum_numbers(5))

# def reverse_string(n):
#   if n == "":
#     return ""
#   return reverse_string(n[1:])+n[0]
# print(reverse_string("moses"))

# def list_sum(n):
#   if len(n) == 0:
#     return 0
#   return n[0] + list_sum(n[1:])
# print(list_sum([1,2,3,4,5]))

# def sum_elements(n):
#   if len(n) == 1:
#     return n[0]
#   return n[0] + count_elements(n[1:])
# print(sum_elements([2, 4, 6, 8, 10]))

# def count_elements(n):
#   if len(n) == 1:
#     return n[0]
#   return count_elements(n[0] + n[1:])
# print(count_elements([2,4,6,8,10]))

# def smallest_number(n):
#   if len(n) == 1:
#     return n[0] 
#   smallest = smallest_number(n[1:])
#   if n[0] < smallest:
#     return n[0]
#   return smallest
# print(smallest_number([4,5,3,7,8]))

def count_occurrences(n, target):
  if len(n) == []:
    return []
  if n == target:
    return n + count_occurrences(n-1)
print(count_occurrences([2, 4, 2, 6, 2, 8], 2))