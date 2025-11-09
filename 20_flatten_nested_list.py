def flat(l):
    res=[]
    for x in l:
        res+=flat(x) if isinstance(x,list) else [x]
    return res
print(flat([1,[2,[3,4],5]]))