class Solution:
    def isBalanced(self, root):
        def depth(node):
            if node is None:
                return 0
            left = depth(node.left)
            right = depth(node.right)
            if left == -1 or right == -1:     # a kid already found a problem
                return -1
            if abs(left - right) > 1:         # see-saw is tilted here
                return -1
            return 1 + max(left, right)

        return depth(root) != -1