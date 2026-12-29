# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = float("-inf")
        # 小函式:從 node 往下走一邊,最多拿多少;順便更新紀錄
        def dfs(node):
            # 終點:空的位置
            if not node:
                # 沒有節點,拿到 0
                return 0
            # 左邊往下走,最多拿多少(一定不是負的)
            left = dfs(node.left)
            # 右邊往下走,最多拿多少(一定不是負的)
            right = dfs(node.right)
            # 記下來:路在這裡轉彎 = 自己 + 左 + 右
            self.res = max(self.res, node.val + left + right)
            # 往上報:自己 + 比較大的那一邊
            # 如果是負的,爸爸不要接比較好 → 報 0
            return max(0, node.val + max(left, right))
        # 從根開始跑。交回的不是答案,不用接
        dfs(root)
        # 答案是紀錄
        return self.res