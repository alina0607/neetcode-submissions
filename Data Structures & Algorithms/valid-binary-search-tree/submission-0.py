# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, low, high):
            # 終點:沒有節點
            if not node:
                # 不會違規
                return True
            # 不在範圍裡就不合格。一樣大也不行
            if not low < node.val < high:
                return False
            # 往左:最大只能到我,high 換成我
            # 往右:最小要比我大,low 換成我
            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)
        # 根上面沒有人,什麼數字都可以
        return dfs(root, float("-inf"), float("inf"))