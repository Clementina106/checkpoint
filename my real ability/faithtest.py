# def sum_natural(n):
#   if n == 1:
#     return 1
#   else:
#     return n+sum_natural(n-1)
# print(f"The sum of natural numbers up to 5 is {sum_natural(5)}")

# def fibonacci(n):
#   if n == 0:
#     return n
#   elif n == 1:
#     return n
#   else:
#     return fibonacci(n-1)+fibonacci(n-2)
# print(fibonacci(20))

# def power(base, exponent):
#   if exponent == 0:
#     return 1
#   elif exponent == 1:
#     return base
#   else:
#     return base*power(base, exponent-1)
# print(power(5,2))

# def slice(text):
#   return text[3:]
# print(slice("Tina"))

# def reverse(text):
#   if not text:
#     return ""
#   else:
#     return text[-1]+reverse(text[:-1])
# print(reverse("python"))

# def is_palindrome(text):
#   if not text:
#     return True
#   if text[0] == text[-1]:
#     return is_palindrome(text[1:-1])
#   return False
# print(is_palindrome("racecar"))

# def sum_digits(n):
#   if n == 0:
#     return 0
#   return n % 10 + sum_digits(n //10)
# print(sum_digits(100007))

# def reverse_integer(n,r = 0):
#   if n == 0:
#     return r
#   return reverse_integer(n//10, r * 10 + (n%10))
# print(reverse_integer(427))