# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter=0

        def height(node):
            nonlocal diameter
            if node is None:
                return 0
            
            # we are doing post order so we first treat left and right
            left_h= height(node.left)
            right_h= height(node.right)
            # when we are at the node we check which is larger the current diameter or left_h+right_h
            diameter= max(diameter,left_h+right_h)
            # when we find the diameter at a node we find the length from the left sub tree all the way to the node and down to the right sub tree and then when we move to the parent of the current node we choose one direction as we are attaching a path to the parent node 
            return 1+max(left_h,right_h)
        
        height(root)
        return diameter
        