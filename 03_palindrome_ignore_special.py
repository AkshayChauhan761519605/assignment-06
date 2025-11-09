s = "A man, a plan, a canal: Panama"
clean = ''.join(ch.lower() for ch in s if ch.isalnum())
print(clean == clean[::-1])