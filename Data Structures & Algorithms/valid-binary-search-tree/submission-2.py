# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        ''' the way to validate this is to check if the current node val is greater than the value of the left sub tree and is lesser than the right sub tree. another way i can solve this is by using inorder traversal i should get an array in ascending order. so i can compare the 2 array we get one from the inorder traversal and the other from sorting it. '''
        def valid_check(node, low:int, high:int)->bool:
            if node is None:
                return True
            
            if not (low < node.val< high):
                return False
            
            return valid_check(node.left,low, node.val) and valid_check(node.right,node.val,high)
        
        return valid_check(root,-math.inf, math.inf)
        