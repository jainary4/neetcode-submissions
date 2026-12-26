# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        '''since this is a binary search tree we check if p.val and q.val is lower than root.left that means the LCA is in the left sub tree if they are greater than root.right then its in the right if they are not that means p,q go in opposite direction or curr is LCA so we return the current'''
        if p.val < root.val and q.val < root.val :
            return self.lowestCommonAncestor(root.left,p,q)
        
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right,p,q)
        
        return root