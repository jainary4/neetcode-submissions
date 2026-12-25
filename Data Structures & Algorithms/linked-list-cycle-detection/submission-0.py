# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        '''we use a fast pointer and a slow pointer to solve this the fast pointer moves 2 steps and the slow pointer moves one 1 step if at any point slow.next= fast that means we have a cyclic linked list if not then not and we will keep going till curr.next is NOT NONE '''
        fast= head
        slow= head
        while fast and fast.next:
            slow= slow.next
            fast= fast.next.next
            if slow is fast:
                return True 
                
        return False
        