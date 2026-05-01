class Solution:
    def pathSum(self, root, s):
        res=[]
        def dfs(n,t,p):
            if not n:
                return
            t+=n.val
            p.append(n.val)
            if not n.left and not n.right and t==s:
                res.append(p[:])
            dfs(n.left,t,p)
            dfs(n.right,t,p)
            p.pop()
        dfs(root,0,[])
        return res
