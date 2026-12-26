# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:  
    def is_same(self,p,q)->bool:
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p and q and p.val!=q.val:
            return False
        
        return self.is_same(p.left, q.left) and self.is_same(p.right,q.right)
    
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        ''' we can solve this by using is_same the logic is to first find which sub tree is the same as the subroot tree and then we return if not we move down the main tree. so we are doing top down pre order.'''
        if not subRoot:
            return True
        if not root:
            return False
        
        if self.is_same(root,subRoot):
            return True
        
        return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
     

        

        