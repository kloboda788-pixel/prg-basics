###
# Counts letters in each word with map()
#
sentence = 'I completely agree with you'

# split() gives a list of words; the lambda changes every word into its length
result = list(map(lambda word: len(word), sentence.split()))

print('Text:', sentence)
print('No. of letters in words:', result)