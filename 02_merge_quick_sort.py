def merge_sort(a):
    if len(a) <= 1: return a
    mid = len(a)//2
    L, R = merge_sort(a[:mid]), merge_sort(a[mid:])
    res = []
    while L and R:
        res.append((L if L[0]<R[0] else R).pop(0))
    return res + L + R

def quick_sort(a):
    if len(a) <= 1: return a
    p = a[0]
    return quick_sort([x for x in a[1:] if x<=p]) + [p] + quick_sort([x for x in a[1:] if x>p])

print(merge_sort([3,1,4,2]))
print(quick_sort([3,1,4,2]))