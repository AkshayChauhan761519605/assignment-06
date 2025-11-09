nums = [5, 2, 9, 1, 7]
k = 2
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] > nums[j]:
            nums[i], nums[j] = nums[j], nums[i]
print("Kth smallest:", nums[k-1])
print("Kth largest:", nums[-k])