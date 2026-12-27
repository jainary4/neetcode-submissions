# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ''' we can solve this by keeping a track fo the max seen and at each node we can compare the values and append good and the next_max val. '''
        def findnum_good(node:TreeNode, max_seen:int)->int:
            if node is None:
                return 0
            
            if node.val >= max_seen:
                good=1
                next_max= node.val
            
            else:
                good=0
                next_max= max_seen
            
            return good+ findnum_good(node.left,next_max)+findnum_good(node.right,next_max)
        
        return findnum_good(root,root.val)
        
        