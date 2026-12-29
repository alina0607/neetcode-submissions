# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # 小函式:一次交回兩個數字(搶 node, 不搶 node)
        def dfs(node):
            # 終點:空的位置
            if not node:
                # 沒有房子,搶不搶都是 0 元。也要交回兩個
                return 0, 0
            # 左邊報上來的:left[0] = 搶左孩子,left[1] = 不搶
            left = dfs(node.left)
            # 右邊報上來的:一樣兩格
            right = dfs(node.right)
            # 搶我:孩子都不能搶,只能拿「不搶」那格
            rob = node.val + left[1] + right[1]
            # 不搶我:孩子可以搶也可以不搶,各挑大的
            skip = max(left) + max(right)
            # 兩個都交給爸爸,讓爸爸決定
            return rob, skip
        # 根上面沒有爸爸,兩個數字挑大的
        return max(dfs(root))