# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        p=[]
        r=[]
        def dfs(node):
            if not node:
                return 
            p.append(node.val)
            if not node.left and not node.right:
                r.append(p[:])
            dfs(node.right)
            dfs(node.left)
            p.pop()
        dfs(root)
        a=[]
        for i in r:
            if sum(i)==targetSum:
                a.append(i)
        return a