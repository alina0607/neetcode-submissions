# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
       
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # p 這一整棵和 q 這一整棵,一模一樣嗎?
        def same(p, q):
            # 兩邊都沒有節點 → 這個位置一樣
            if not p and not q:
                return True
            # 只有一邊有節點,或數字不一樣 → 不一樣
            # 前面先擋 None,後面才能拿 .val
            if not p or not q or p.val != q.val:
                return False
            # 再比左邊那一對、右邊那一對,都要一樣
            # 左邊是 False 的話,and 就不會再比右邊
            return same(p.left, q.left) and same(p.right, q.right)
        # 大樹的每個節點都走一次,找得到就交回 True
        def dfs(node):
            # 大樹走到底了,這裡找不到
            if not node:
                return False
            # 拿 node 當起點:這一整棵跟小樹一樣嗎?
            if same(node, subRoot):
                # 找到了,不用再找
                return True
            # 不是這裡 → 去左邊找,再去右邊找
            # 左邊找到了,or 就不會再找右邊
            return dfs(node.left) or dfs(node.right)
        # 從大樹的根開始找
        return dfs(root)