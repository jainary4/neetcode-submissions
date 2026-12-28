# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ''' we can solve it using BFS when we use the level vairable in BFS it tracks the size of the queue and since we are going from left to right the last element or when i= len(queue)-1 is the element to add in the right_view list'''
        if root is None:
            return []

        right_view:list[int]=[]
        queue= deque()
        queue.append(root)
        while len(queue)>0:
            level= len(queue)
            for i in range(level):
                current= queue.popleft()
                if i==level-1:
                    right_view.append(current.val)
                
                if current.left is not None:
                    queue.append(current.left)
                
                if current.right is not None:
                    queue.append(current.right)
        
        return right_view
        