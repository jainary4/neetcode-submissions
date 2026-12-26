# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        ''' on a BST inorder traversal will give us element in assending order so the kth smallest element is the kth element in our inorder traversal list. so we can do inorder traversal ass all the element to a list and then return the kth element'''
        inorder_list:list[int]=[]
        def dfs_inorder(node)->None:
            nonlocal inorder_list
            if node is None:
                return
            
            dfs_inorder(node.left)
            inorder_list.append(node.val)
            dfs_inorder(node.right)
        
        dfs_inorder(root)
        print(inorder_list)
        return inorder_list[k-1]
        