def findSmallestMissing(nums):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == mid:
            left = mid + 1
        else:
            right = mid - 1
    return left


print("The smallest missing element is", findSmallestMissing([0,1,2,6,9,11,15]))  
print("The smallest missing element is", findSmallestMissing([1,2,3,4,6,9,11,15]))  
