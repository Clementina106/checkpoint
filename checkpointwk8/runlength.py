# def run_length(string):
#   if not string:
#     return ""
#   result = ""
#   temp = string[0]
#   count = 0
#   i = 0
#   while i < len(string):
#     if string[i] != temp:
#       result += temp + str(count)
#       temp = string[i]
#       count = 1
#     else:
#       count += 1
#     i += 1
#   result += temp + str(count)
#   return result

def replicate(string):
  res = ""
  temp = ""
  for char in string:
    if char.isdigit():
      res += (temp * int(char))
    temp = char
  return res
print(replicate("a12b1"))

# def run_length(string):
#   dic = {}
#   result = ""
#   for char in string:
#     if char in dic:
#       dic[char] = dic[char] + 1
#     else:
#       dic[char] = 1
#   for keys, values in dic.items():
#     result += str(keys) + str(values)
#   return result
# print(run_length("aaaaaaaaaaaab"))

