def prime_number_checker(n):
  prime = []
  count = 0
  for num in range(2, n+1):
    is_prime = True
    for divisor in range(2, num):
      if num % divisor == 0:
        is_prime = False
    if is_prime == True:
        prime.append(num)
  for num in prime:
    count += num  
  if is_prime:
    print(f"{n} is a prime")
  else:
    print(f"{n} is not a prime")
  return(f"primes up to {n}: {prime}\nSum of primes: {count}")
n=7
print(prime_number_checker(n))

