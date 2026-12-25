# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ''' we solve it using 2 pointers one for prev, one for current and one for nxt so that we have a holder for curr.next before we update it with prev'''
        curr= head
        prev= None # at the begning prev is the previous element to head which is None
        while curr:
            nxt= curr.next
            curr.next= prev
            prev= curr
            curr=nxt

        return prev # we return prev because the while loop stops when curr is None at that point prev is the last element of the original linked list or the first of the reversed.         