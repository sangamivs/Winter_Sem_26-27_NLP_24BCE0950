import nltk
nltk.download('inaugural')
from nltk.corpus import inaugural
print(inaugural.fileids())
print("Obama")
inaugural.words(fileids='2009-Obama.txt')[:50]
print(inaugural.words(fileids='2009-Obama.txt')[:50])
print("Trump")
inaugural.words(fileids='2017-Trump.txt')[:50]
print(inaugural.words(fileids='2017-Trump.txt')[:50])
print("Lincoln")
inaugural.words(fileids='1861-Lincoln.txt')[:50]
print(inaugural.words(fileids='1861-Lincoln.txt')[:50])
