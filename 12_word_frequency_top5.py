from collections import Counter
words=open("text.txt").read().split()
for w,c in Counter(words).most_common(5): print(w,c)