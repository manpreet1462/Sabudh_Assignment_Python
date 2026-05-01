def singleNumber(nums):
    xor=0
    for n in nums:
        xor^=n
    diff=xor&-xor
    x=y=0
    for n in nums:
        if n&diff:
            x^=n
        else:
            y^=n
    return [x,y]

print(singleNumber([1,2,1,3,2,5]))
print(singleNumber([-1,0]))
print(singleNumber([0,1]))
