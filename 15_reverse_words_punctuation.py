import re
s="Hello, world!"
words=re.findall(r'\w+|[^\w\s]',s)
reversed_words=words[::-1]
print(' '.join(reversed_words))