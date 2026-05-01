def isSumTree(root):
    def sumCheck(node):
        if not node:
            return 0
        if not node.left and not node.right:
            return node.val
        left_sum = sumCheck(node.left)
        right_sum = sumCheck(node.right)
        if left_sum == -1 or right_sum == -1 or node.val != left_sum + right_sum:
            return -1
        return node.val + left_sum + right_sum
    return sumCheck(root) != -1