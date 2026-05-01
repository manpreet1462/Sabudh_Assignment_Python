def maxSubArray(nums):
    max_sum=cur=nums[0]
    for n in nums[1:]:
        cur=max(n,cur+n)
        max_sum=max(max_sum,cur)
    return max_sum

print(maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))
print(maxSubArray([1]))
print(maxSubArray([5,4,-1,7,8]))
