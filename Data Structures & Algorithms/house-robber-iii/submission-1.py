# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        self.maxValue = 0

        #return rob,skip
        def dfs(node):

            if not node: return (0,0)
            left = dfs(node.left)
            right =dfs(node.right)

            rob = node.val+left[1]+right[1]
            skip = max(left)+max(right)
            self.maxValue = max(self.maxValue,max(rob,skip))
            return (rob,skip)

        dfs(root)
        return self.maxValue