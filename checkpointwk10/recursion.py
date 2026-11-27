# def ascending(n):
#   if n == 1:
#     print(1, end= " ")
#     return
#   ascending(n-1)
#   print(n, end= " ")
# ascending(5)

# def ascending(n):
#   for i in range(n,0,-1):
#     print(i, end= " ")
# ascending(5)

# def ascending(n):
#   total = 1
#   for i in range(1, n+1):
#     total *= i
#   return(total)
# print(ascending(5))

# def reverse_list(n):
#   if len(n) <= 1:
#     return n[0]
#   top = n.pop(0)
#   reverse_list(n)
#   n.append(top)
#   return n
# print(reverse_list([1,2,3,4]))

# def largest_num(n):
#   if len(n) <= 1:
#     return n[0]
#   largest = largest_num(n[1:])
#   if n[0] > largest:
#     return n[0]
#   return largest
# print(largest_num([4, 9, 2, 15, 7]))

# def largest_num(number):
#   largest = number[0]
#   for num in number:
#     if num > largest:
#       largest = num
#   return largest
# print(largest_num([4,8,10,30,90,98]))

# def count_element(number):
#   count = 0
#   for num in number:
#     count += 1
#   return count
# print(count_element([2, 4, 6, 8]))


# def count_even(number):
#   count = 0
#   for num in number:
#     if num % 2 == 0:
#       count += 1
#   return count
# print(count_even([2, 5, 8, 9, 10, 13]))

# def count_odd(number):
#   count = 0
#   for num in number:
#     if num % 2 != 0:
#       count += 1
#   return count
# print(count_odd([2, 5, 8, 9, 10, 13, 15]))

# def count_elements(n):
#   if len(n) <= 1:
#     return n[0]
#   return n[0] + count_elements(n[1:])
# print(count_elements([2, 4, 6, 8]))

# def count_chars(n):
#   if n == "":
#     return 0
#   return 1 + count_chars(n[1:])
# print(count_chars("python"))

# def count_chars(n):
#   count = 0
#   for char in n:
#     count += 1
#   return count
# print(count_chars("python"))

# def is_palindrome(n):
#   if len(n) <= 1:
#     return True
#   if n[0] != n[-1]:
#     return False
#   return is_palindrome(n[1:-1])
# print(is_palindrome("racecar"))

def is_palindrome(n):
  left = n[0]
  right = n[-1]
  for num in range(len(n)//2):
    if left != right:
      return False
    else:
      return True
print(is_palindrome("race"))