import nltk
nltk.download('brown')
from nltk.corpus import brown
print(brown.categories())

print(brown.words(categories='fiction')[:10])

print(brown.words(categories='adventure')[:10])

