
class Solution:
    def pathSum(self,root:Optional[TreeNode],targetSum:int)->int:
        p=[]
        r=0

        def dfs(node):
            nonlocal r
            if not node:
                return

            p.append(node.val)
            t=sum(p)

            if t==targetSum:
                r+=1

            dfs(node.right)
            dfs(node.left)
            p.pop()

        def solve(node):
            if not node:
                return

            p.clear()
            dfs(node)

            solve(node.left)
            solve(node.right)

        solve(root)
        return r
