"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        '''the logic for this problem is to use a hashmap to connect old existing nodes to new copy nodes'''
        old_to_new={}
        def clone(node):
            if node in old_to_new:
                return old_to_new[node]
            
            copy= Node(node.val)
            old_to_new[node]=copy
            for neighbor in node.neighbors:
                copy.neighbors.append(clone(neighbor))

            return copy
        
        if node is None:
            return None
        return clone(node)
        