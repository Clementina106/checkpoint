def wordfrequency(sentence):
  new = {}
  for word in sentence.lower().split():
    word = word.strip(".,!?")
    if word in new:
      new[word] += 1
    else:
      new[word] = 1

    less_word = ""
    count = 0

    for word in new:
      if new[word] > count:
        count = new[word]
        less_word = word

    return f"{less_word} - {count}"

sentence = "Python is fun, and Python is powerful!"
print(wordfrequency(sentence))