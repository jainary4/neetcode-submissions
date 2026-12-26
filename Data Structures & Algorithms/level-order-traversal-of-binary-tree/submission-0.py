# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result:list[list[int]]=[]
        def dfs_pre_order(node,level):
            '''the logic is to do a pre order traversal and add the elements to a list at each point we ask what is the level we are at and then we add a new list for that level and then we add the node's val and then we call it on the left and the right'''
            if not node:
                return 
            
            if level==len(result):
                result.append([])
            
            result[level].append(node.val)
            dfs_pre_order(node.left,level+1)
            dfs_pre_order(node.right,level+1)
        
        dfs_pre_order(root,0)
        return result