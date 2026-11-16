# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque([root])
        res = []

        while queue:
            layer = []
            for _ in range(len(queue)):
                curr = queue.popleft()
                if curr:
                    layer.append(curr.val)
                    queue.append(curr.left)
                    queue.append(curr.right)
            if layer:
                res.append(layer)

        return res
                
                



            