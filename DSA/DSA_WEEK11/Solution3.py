class Solution:
    def zigzagLevelOrder(self, root):
        if not root:
            return []
        res = []
        q = [root]
        f = True
        while q:
            s = []
            n = []
            for x in q:
                s.append(x.val)
                if x.left:
                    n.append(x.left)
                if x.right:
                    n.append(x.right)
            if not f:
                s.reverse()
            f = not f
            res.append(s)
            q = n
        return res
