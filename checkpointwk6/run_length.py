def run_length(string):
  dic = {}
  result = ""
  for char in string:
    if char in dic:
      dic[char] = dic[char] + 1
    else:
      dic[char] = 1
  for keys, values in dic.items():
    result += f"{keys}{values}"
  return result
print(run_length("aaabbc"))