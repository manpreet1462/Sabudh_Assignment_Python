class Solution:
    def zigzagLevelOrder(self, root):
        if not root:
            return []
        q=[root]
        res=[]
        f=1
        while q:
            t=[]
            n=[]
            for x in q:
                t.append(x.val)
                if x.left:
                    n.append(x.left)
                if x.right:
                    n.append(x.right)
            if not f:
                t.reverse()
            f^=1
            res.append(t)
            q=n
        return res
