
sentence = input('Enter a sentence: ')
sentence = sentence.strip('.,!?')
sentence = sentence.lower()
words = sentence.split()
common_word = 'None'
count = 0

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
    if word_count[word] > count:
        common_word = word
        count = word_count[word]

print(word_count)
print('Most common word:', common_word)
print('Count:', count)
