# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# from collections import deque

class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        result=[]
        queue=deque([root])
        while queue:
            levelSize=len(queue)
            maxxAmount=float('-inf')
            level=[]
            for i in range(levelSize):
                node=queue.popleft()
                maxxAmount=max(node.val, maxxAmount)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(maxxAmount)
        return result
