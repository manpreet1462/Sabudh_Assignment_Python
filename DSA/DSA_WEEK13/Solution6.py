def minKBitFlips(nums,k):
    n=len(nums)
    f=[0]*n
    cur=0
    ans=0
    for i in range(n):
        if i>=k:
            cur^=f[i-k]
        if nums[i]^cur==0:
            if i+k>n:
                return -1
            ans+=1
            cur^=1
            f[i]=1
    return ans
