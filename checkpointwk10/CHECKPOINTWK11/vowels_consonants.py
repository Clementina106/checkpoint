def count_letters(text):
  vowel = 0
  consonant = 0
  for char in text.lower():
    if char in "aeiou":
     vowel += 1
    else:
      if char in "bcdfghjklmnpqrstvwxyz":
        consonant += 1
  return (vowel, consonant)
print(count_letters("rhythm"))