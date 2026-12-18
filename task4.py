
import nltk
from nltk.probability import ConditionalFreqDist

text1 = """India, officially the Republic of India,[j][20] is a country in South Asia. It is the world's seventh-largest country by area and its most populous.[21] Bounded by the Indian Ocean on the south, the Arabian Sea on the southwest, and the Bay of Bengal on the southeast, it shares land borders with Pakistan to the west,[k] China, Nepal, and Bhutan to the north, and Bangladesh and Myanmar to the east. In the Indian Ocean, India is near Sri Lanka and the Maldives.[l]"""

cfd = ConditionalFreqDist((len(word), word) for word in text1.split())

print(cfd[3].most_common())

