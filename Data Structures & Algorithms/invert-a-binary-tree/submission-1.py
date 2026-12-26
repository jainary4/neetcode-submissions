# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        '''when doing recursion problems we need to keep 3 things in mind what happens when root is null , assum that the recursive calls on the left and right sub tree do their job and given the left and the right sub tree results what does the current node do and what does it return to its parent'''
        if not root:
            return root
        
        # we will do pre order inversion so we will first invert the left and the right child of the root and then we will go deeper 
        left = self.invertTree(root.left) # goes deeper on the left subtree 
        right= self.invertTree(root.right) # goes deeper on the right sub tree
        root.right=  left
        root.left= right
        return root 
        
        