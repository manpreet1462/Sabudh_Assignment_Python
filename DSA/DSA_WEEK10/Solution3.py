def subtreeSum(root):
    if not root:
        return 0
    return root.val + subtreeSum(root.left) + subtreeSum(root.right)

def checkSubtreeSum(root, target):
    if not root:
        return False
    if subtreeSum(root) == target:
        return True
    return checkSubtreeSum(root.left, target) or checkSubtreeSum(root.right, target)