def word_freq_counter():
  dic = {}
  user_input = input("Enter sentence: ").lower().split()
  for word in user_input:
    word = word.split(".,;:/?#$%^&*()[]@")
    if word in dic:
      dic[word] += 1
    else:
      dic[word] = 1
  return dic
print(word_freq_counter())