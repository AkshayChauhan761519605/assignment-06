a=[2,4,3,5,6,7,8,9]
target=10
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==target: print(a[i],a[j])