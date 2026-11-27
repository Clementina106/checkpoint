# def not_prime(n):
#   not_prime = []
#   for num in range(2, n+1):
#     is_prime = True
#     for divisor in range(2, num):
#       if num % divisor == 0:
#         is_prime = False

#     if not is_prime:
#       not_prime.append(num)
#   return not_prime
# print(not_prime(12))

# def prime(n):
#   not_prime = []
#   for num in range(2, n+1):
#     is_prime = True
#     for divisor in range(2, num):
#       if num % divisor == 0:
#         is_prime = False   
#     if not is_prime:
#       not_prime.append(num)
#   if not is_prime:
#     return not_prime
#   return f"{n} is a prime number"
# print(prime(12))

# def prime_factors(n):
#   factors = []
#   divisor = 2
#   while n > 1:
#     if n % divisor == 0:
#       factors.append(divisor)
#       n = n//divisor
#     else:
#       divisor += 1
#   return factors
# print(prime_factors(24))

# def fibonacci(n):
#   seq = [0,1]
#   a = 0
#   b = 1
#   c = a + b
#   for num in range(1, n-1):
#     seq.append(c)
#     a = b
#     b = c
#     c = a + b
#   print(*seq, sep=", ")
# print(fibonacci(8))

def transpose(matrix):
  for i in range(len(matrix)):
    for j in range(i+1,len(matrix[i])):
      matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
  return matrix
print(transpose([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20],[21,22,23,24,25]]))