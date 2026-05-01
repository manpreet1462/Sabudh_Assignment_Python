class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right

def generate(n):
    if n==0:
        return []
    return solve(1,n)

def solve(l,r):
    if l>r:
        return [None]
    res=[]
    for i in range(l,r+1):
        left=solve(l,i-1)
        right=solve(i+1,r)
        for a in left:
            for b in right:
                root=TreeNode(i)
                root.left=a
                root.right=b
                res.append(root)
    return res
