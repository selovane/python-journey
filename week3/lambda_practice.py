
sentence = input('Enter a sentence: ')
words = sentence.split()
for i in range(len(words)):
    words[i] = words[i].strip('.,!?')
    words[i] = words[i].lower()

word_count = {}
for word in words:
    if len(word):
        word_count[word] = word_count.get(word, 0) + 1

word_count = dict(sorted(word_count.items(), key=lambda pair: pair[1], reverse=True))
for key, value in word_count.items():
    print(f'{key}: {value}')
