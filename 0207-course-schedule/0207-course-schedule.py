from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj=[[] for _ in range(numCourses)]
        ind=[0]*numCourses

        for a, b in prerequisites:
            adj[b].append(a)
            ind[a] += 1
        q = deque()
        for i in range(numCourses):
            if ind[i] == 0:
                q.append(i)

        c=0
        while q:
            n=q.popleft()
            c+=1

            for x in adj[n]:
                ind[x]-=1

                if ind[x]==0:
                    q.append(x)

        return c==numCourses