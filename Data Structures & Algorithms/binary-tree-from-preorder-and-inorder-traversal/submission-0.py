# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_index: dict[int,int]= {inorder[i]:i for i in range(len(inorder))}
        preorder_iter= iter(preorder)

        def helper(left:int, right:int)->TreeNode:
            if left>right:
                return None
            
            root_val= next(preorder_iter)
            root=TreeNode(root_val)
            mid= inorder_index[root_val]
            root.left= helper(left,mid-1)
            root.right= helper(mid+1,right)
            return root
    
        return helper(0,len(inorder)-1)

        


        