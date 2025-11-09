def perm(s, pre=""):
    if not s: print(pre)
    for i in range(len(s)): perm(s[:i]+s[i+1:], pre+s[i])
perm("abc")