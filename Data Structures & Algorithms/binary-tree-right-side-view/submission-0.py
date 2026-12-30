# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        # 空的樹,沒有任何一層
        if not root:
            return []

        
        res = []
        # q = 排隊的管子:後面排進去,前面拿出來
        # deque() 裡面要放 list,所以寫 [root]
        q = deque([root])
        # 管子裡還有節點,就再做一輪。一輪 = 一層
        while q:
            # 這一層的籃子,每一輪都換新的
            level = []
            # 現在管子裡剛好是一整層,只拿這麼多個
            # len(q) 只在開始時數一次,後面排進來的不算
            for _ in range(len(q)):
                # 從最前面拿一個
                node = q.popleft()
                # 數字放進這一層的籃子
                level.append(node.val)
                # 有左孩子,就去後面排隊
                if node.left:
                    q.append(node.left)
                # 有右孩子,也去後面排隊
                if node.right:
                    q.append(node.right)
            # 由左到右拿的,所以最後一個就是最右邊
            # level[-1] = 最後一格
            res.append(level[-1])
        # 管子空了,每一層都做完
        return res