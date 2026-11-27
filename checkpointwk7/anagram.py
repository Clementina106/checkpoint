def anagram(word1, word2):
  dic1 = {}
  dic2 = {}
  for char in word1:
    if char in dic1:
      dic1[char] = dic1[char] + 1
    else:
      dic1[char] = 1
  for char in word2:
    if char in dic2:
      dic2[char] = dic2[char] + 1
    else:
      dic2[char] = 1

  if dic1 == dic2:
    return f"Anagram"
  return f"Not an anagram"
print(anagram( "listen", "silent"))

