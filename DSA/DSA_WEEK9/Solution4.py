def hasOnlyOneChild(preorder):
    n = len(preorder)
    for i in range(n - 1):
        next_diff = preorder[i] - preorder[i + 1]
        last_diff = preorder[i] - preorder[-1]
        if next_diff * last_diff < 0:
            return "No"
    return "Yes"

print(hasOnlyOneChild([20, 10, 11, 13, 12]))  
print(hasOnlyOneChild([15, 30, 25, 18, 20]))  
