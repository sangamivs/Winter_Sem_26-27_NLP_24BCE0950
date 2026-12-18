# Obama Inaugural Speech

import nltk
from nltk.corpus import inaugural

nltk.download('inaugural')

print("Obama")

words=inaugural.words(fileids='2009-Obama.txt')[:100]

print(words)

f1 = nltk.FreqDist(inaugural.words(fileids='2009-Obama.txt')[:100])

print(f1)
print(f1.most_common(10))

text = """During Barack Obama's second presidential term, Accenture
helped the US government improve its technology services. It worked
on HealthCare.gov, fixing technical issues and improving online
health insurance enrolment."""

fd = nltk.FreqDist(text.split())

print(fd)
print(fd.most_common(10))

