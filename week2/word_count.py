
sentence = input('Enter a sentence: ')
words = sentence.split()
for i in range(len(words)):
    words[i] = words[i].strip('.,!?')
    words[i] = words[i].lower()

common_word = None
count = 0

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
    if word_count[word] > count:
        common_word = word
        count = word_count[word]

for key, value in word_count.items():
    print(f'{key}: {value}')

print('Most common word:', common_word)
print('Count:', count)
