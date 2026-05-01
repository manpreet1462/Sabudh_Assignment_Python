class Solution:
    def orangesRotting(self, grid):
        m = len(grid)
        n = len(grid[0])
        q = []
        fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j, 0))
                elif grid[i][j] == 1:
                    fresh += 1
        t = 0
        d = [(1,0),(-1,0),(0,1),(0,-1)]
        while q:
            r, c, tm = q.pop(0)
            t = tm
            for dr, dc in d:
                nr, nc = r+dr, c+dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc, tm+1))
        return t if fresh == 0 else -1
