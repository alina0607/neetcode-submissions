# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
        # p 這一整棵和 q 這一整棵,一模一樣嗎?
    def same(self, p, q):
        # 兩邊都沒有節點 → 這個位置一樣
        if not p and not q:
            return True
        # 只有一邊有節點,或數字不一樣 → 不一樣
        # 前面先擋 None,後面才能拿 .val
        if not p or not q or p.val != q.val:
            return False
        # 再比左邊那一對、右邊那一對,都要一樣
        # 左邊是 False 的話,and 就不會再比右邊
        return self.same(p.left, q.left) and self.same(p.right, q.right)

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        return self.same(p, q)