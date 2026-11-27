# def fizzbuzz_plus(n):
#   if (n % 3 == 0) and (n % 5 == 0) and (n % 7 == 0):
#     print("FizzBuzzBazz")
#   elif n % 3 == 0 and n % 5 == 0:
#     print("FizzBuzz")
#   elif n % 3 == 0 and n % 7 == 0:
#     print("FizzBazz")
#   elif n % 5 == 0 and n % 7 == 0:
#     print("BuzzBazz")
#   elif n % 3 == 0:
#     print("Fizz")
#   else:
#     return n
#   if n == 0:
#     return []
# fizzbuzz_plus(15)

def fizzbuzz_plus(n):
  if n == 0:
    return []

  dic = {
  3: "Fizz",
  5: "Buzz",
  7: "Bazz"
}
  result = ""
  for key in dic.keys():
    if n % key == 0:
      result += dic[key]
  return result or n 
print(fizzbuzz_plus(15))