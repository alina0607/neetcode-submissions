# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxValue = float("-inf")

        #return take,pass
        def dfs(node):
            if not node: return (0,0)

            left = dfs(node.left)
            right = dfs(node.right)
            #turn here
            value = max(left) + max(right) + node.val
            self.maxValue = max(self.maxValue,value)
            #take pass
            return (max(max(left), max(right)) + node.val,0)
            #return (max(left + right) + node.val, 0)
        dfs(root)
        return self.maxValue
