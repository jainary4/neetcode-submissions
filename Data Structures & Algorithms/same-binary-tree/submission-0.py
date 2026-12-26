# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        ''' we can solve this by doing a pre order traversal and at each point we check if both p and q are none then we return true , if either is none then its false and if they exist but their values dont match we return false and then we call it for left and right and do the same'''
        if p is None and q is None:
            return True
        if p is None and q is not None or q is None and p is not None:
            return False
        if p and q and p.val!=q.val:
            return False
        
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)

        