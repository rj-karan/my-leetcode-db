class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        r=len(mat)
        c=len(mat[0])
        d=[(0,1),(0,-1),(1,0),(-1,0)]
        q=deque()
        for i in range(r):
            for j in range(c):
                if mat[i][j]==0:
                    q.append((i,j))
                else:
                    mat[i][j]=float('inf')
        while q:
            row,col=q.popleft()
            for dr,dc in d:
                nr,nc=row+dr,col+dc
                if 0<=nr<r and 0<=nc<c and mat[nr][nc] > mat[row][col]+1:
                     mat[nr][nc]=mat[row][col]+1
                     q.append((nr,nc))
        return mat
