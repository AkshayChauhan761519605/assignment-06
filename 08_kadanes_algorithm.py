a=[-2,1,-3,4,-1,2,1,-5,4]
max_sum=cur=a[0]
for x in a[1:]:
    cur=max(x,cur+x); max_sum=max(max_sum,cur)
print(max_sum)