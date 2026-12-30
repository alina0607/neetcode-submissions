# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, big):
            # 終點:沒有節點
            if not node:
                # 0 個好節點
                return 0
            # 我不比 big 小 → 我是好節點,算 1 個
            # 一樣大也算,所以是 >=
            good = 1 if node.val >= big else 0
            # 把我也算進來,再帶給孩子
            big = max(big, node.val)
            # 自己 + 左邊有幾個 + 右邊有幾個
            # 左右帶的是同一個 big
            return good + dfs(node.left, big) + dfs(node.right, big)
        # 從根開始。路上只有根自己,所以帶 root.val
        return dfs(root, root.val)