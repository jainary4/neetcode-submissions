# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # we can do bottom up here find the height from the left and right children and at each point we check  if (left_h-right_h) in {-1,0,1} and we keep going up the tree the way to do it is in post order we find the balance in left , in right and when we are at the node we check for the condition 

        def balance(node):
            if node is None:
                return 0
            
            height_left= balance(node.left)
            if height_left==-1:
                return -1
            height_right= balance(node.right)
            if height_right==-1:
                return -1

            # now we are at the node we first check for the condition 
            if abs(height_left-height_right) >1:
                return -1
            
            return 1+max(height_left,height_right)
    
        return balance(root)!=-1

        