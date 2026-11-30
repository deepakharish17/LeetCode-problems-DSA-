# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#  if((p==null && q!=null)||(p!=null && q==null)){
#             return false;
#         }
#         if(p.val != q.val){
#             return false;
#         }

#         boolean left = isSameTree(p.left, q.left);
#         boolean right = isSameTree(p.right, q.right);

#         return left && right;
#     }

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:

        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val != q.val:
            return False
        
        left=self.isSameTree(p.left,q.left)
        right=self.isSameTree(p.right,q.right)
        return left and right
    