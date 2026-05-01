class Solution:
    def canFinish(self, numCourses, prerequisites):
        adj = [[] for _ in range(numCourses)]
        indeg = [0] * numCourses
        for a, b in prerequisites:
            adj[b].append(a)
            indeg[a] += 1
        q = []
        for i in range(numCourses):
            if indeg[i] == 0:
                q.append(i)
        c = 0
        while q:
            x = q.pop(0)
            c += 1
            for n in adj[x]:
                indeg[n] -= 1
                if indeg[n] == 0:
                    q.append(n)
        return c == numCourses
