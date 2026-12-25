# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        '''the way we solve this by using 2 pointers and a dummy node. the logic is that we know we need to remove nth element from the last so we can have 2 pointers left and right we can set right and left apart by n first and both right and left will start at a dummy node so that if we remove the head we have a way to still get the new head which will be head.next of the linked list before deleting dummy makes sure every node has a previous in the linked list. we then increment right and left till right.next is not None at that point right is at the end element of the linked list and left is one behind the node to be deleted because the gap between them is n and we need to delete the nth from the last so left.next is the element to delete so we assign left.next= left.next.next and we return dummy.next'''
        dummy= ListNode(0,head)
        right=dummy
        left=dummy
        for i in range(n):
            right=right.next
        
        while right.next is not None:
            right=right.next
            left=left.next
        
        left.next= left.next.next
        return dummy.next


        