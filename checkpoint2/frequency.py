def word_frequency(word):
  dic = {}
  for char in word.split():
    if char in dic:
      dic[char] += 1
    else:
      dic[char] = 1
  return dic


words = input("Input: ")
print(word_frequency(words))
