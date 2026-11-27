def fizzbuzz_plus(n):
  if n == 0:
    return []
  dic = {
    3: "Fizz",
    5: "Buzz",
    7: "Bazz"
  } 
  result = ""
  for key, value in dic.items():
    if n % key == 0:
      result += dic[key]
  return result or n
print(fizzbuzz_plus(105))