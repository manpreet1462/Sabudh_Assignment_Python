def isIdentical(root1, root2):
    if not root1 and not root2:
        return True
    if not root1 or not root2:
        return False
    return (root1.val == root2.val and 
            isIdentical(root1.left, root2.left) and 
            isIdentical(root1.right, root2.right))