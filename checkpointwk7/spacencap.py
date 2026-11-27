def remove_spaces_and_capitalized_words(sentence):
  new = ""
  spacesless = ""
  for word in sentence.split():
    word = word[0].upper()+ word[1:].lower()
    new += word + " "
    spacesless += word
    
  return f"Capitalized: {new}\nNo spaces: {spacesless}  "
print(remove_spaces_and_capitalized_words("hello world from python"))