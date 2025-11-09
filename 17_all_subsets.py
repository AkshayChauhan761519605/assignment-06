def subsets(a):
    res=[[]]
    for x in a: res += [r+[x] for r in res]
    return res
print(subsets([1,2,3]))