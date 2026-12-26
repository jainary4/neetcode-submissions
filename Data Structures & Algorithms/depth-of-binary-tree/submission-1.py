# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # the idea is to find the depth of the left and the right sub tree and then return the max of the 2 
        if root is None:
            return 0
        
        def depth_calculator(node, depth):
            # it takes a node it will travel in a direction and will keep updating the depth until it hits a leave node when node.right and node.left are both null 
            if node is None:
                return depth
            left_depth= depth_calculator(node.left,depth+1)
            right_depth= depth_calculator(node.right,depth+1)
            return max(left_depth, right_depth)
        
        return  depth_calculator(root,0)

        