# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        que = deque([root])
        res = []
        while que:
            layer = []
            for i in range(len(que)):
                node = que.popleft()
                if node:
                    layer.append(node.val)
                    que.append(node.left)
                    que.append(node.right)
            if layer:
                res.append(layer)
        return res



            