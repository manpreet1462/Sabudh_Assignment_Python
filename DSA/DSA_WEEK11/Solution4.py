class Solution:
    def pacificAtlantic(self, heights):
        if not heights:
            return []
        m = len(heights)
        n = len(heights[0])
        pac = set()
        atl = set()

        def dfs(r, c, vis, prev):
            if (r, c) in vis or r < 0 or c < 0 or r >= m or c >= n or heights[r][c] < prev:
                return
            vis.add((r, c))
            dfs(r+1, c, vis, heights[r][c])
            dfs(r-1, c, vis, heights[r][c])
            dfs(r, c+1, vis, heights[r][c])
            dfs(r, c-1, vis, heights[r][c])

        for i in range(m):
            dfs(i, 0, pac, heights[i][0])
            dfs(i, n-1, atl, heights[i][n-1])
        for j in range(n):
            dfs(0, j, pac, heights[0][j])
            dfs(m-1, j, atl, heights[m-1][j])

        res = []
        for i in range(m):
            for j in range(n):
                if (i, j) in pac and (i, j) in atl:
                    res.append([i, j])
        return res
