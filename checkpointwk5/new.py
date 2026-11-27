# def non_repeating(s):
#   dic = {}
#   two = []
  
#   for char in s.lower():
#     if char in dic:
#       dic[char] = dic[char]+1
#     else:
#       dic[char] = 1
#   for key,value in dic.items():
#     if value == 2:
#       two.append(key)
#   return f"{two[0]}\n{two[1]}\n{two[2]}"
# print(non_repeating("aabbCccddeee"))
def longest_word(sentence):
  dic = {}
  sentence = sentence.split()
  for word in sentence:
    new = ""
    if not word.isalnum():
        new += word
    if word in dic:
      dic[word] = dic[word] + 1
    else:
      dic[word] = 1
  longest_word = ""
  count = 0
  for key, value in dic.items():
      if len(key) > count:
        count = len(key)
        longest_word = key
  return longest_word
print(longest_word("i love my, mother. generator"))
    