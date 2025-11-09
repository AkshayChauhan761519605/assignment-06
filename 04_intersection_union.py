a, b = [1,2,3,4], [3,4,5]
inter = [x for x in a if x in b]
union = a + [x for x in b if x not in a]
print(inter, union)