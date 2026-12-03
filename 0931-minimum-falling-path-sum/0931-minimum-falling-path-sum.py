from functools import lru_cache

class Solution:
    def minFallingPathSum(self,matrix):
        n=len(matrix)

        @lru_cache(None)
        def f(i,j):
            if j<0 or j>=n:
                return float('inf')

            if i==n-1:
                return matrix[i][j]

            l=f(i+1,j-1)
            d=f(i+1,j)
            r=f(i+1,j+1)

            return matrix[i][j]+min(l,d,r)

        a=float('inf')

        for j in range(n):
            a=min(a,f(0,j))

        return a