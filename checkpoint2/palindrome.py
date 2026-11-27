word = input("Input: ")

def is_palindrome(word):
  for char in range(len(word)//2):
    if word[char] != word[-char-1]:
      return False
  return True

if is_palindrome(word):
  print("palindrome")
else:
  print(f"{word}: Not a palidrome")