def palindrome(sentence):
  sentence = sentence.lower()
  left = 0
  right = len(sentence)-1
  while left < right:
    if not sentence[left].isalnum():
      left += 1
      continue
    if not sentence[right].isalnum():
      right -= 1
      continue
    if sentence[left] != sentence[right]:
      return("Not a palindrome")
    
    left += 1
    right -= 1
  return("Palindrome")
sentence = "Was it a car or a cat I saw?"
print(palindrome(sentence))
   