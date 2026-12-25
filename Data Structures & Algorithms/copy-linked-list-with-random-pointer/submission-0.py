"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        ''' we can solve this problem using a hash map we are creating a deep copy that means we need to clone the given list to us again and we can use a hash map for it the hash map with connect nodes of the old list to the ones in the copy. dict[Node,Node] we can add a new element to the copy using the dict. the key will be the node of the old list and the value will be a new node we add to the corresponding old value'''
        if head is None:
            return head
        
        old_to_new= {}
        curr=head
        while curr:
            old_to_new[curr]= Node(curr.val)
            curr=curr.next
        
        # now we need to do the wiring
        curr=head
        while curr:
            copy= old_to_new[curr]
            copy.next= old_to_new.get(curr.next)
            copy.random= old_to_new.get(curr.random)
            curr= curr.next
        
        return old_to_new[head]

        