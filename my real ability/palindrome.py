def palindrome(word):
  left = 0
  right = len(word)-1
  while left < right:
    if word[left] != word[right]:
      return f"{word} is not palindrome"
    left += 1
    right -= 1
  return f"{word} is palindrome"
print(palindrome("racecar"))
print(palindrome("hello"))
  
