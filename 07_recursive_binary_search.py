def search(a, x, l, r):
    if l>r: return -1
    m=(l+r)//2
    if a[m]==x: return m
    return search(a,x,m+1,r) if a[m]<x else search(a,x,l,m-1)
print(search([1,3,5,7,9],7,0,4))