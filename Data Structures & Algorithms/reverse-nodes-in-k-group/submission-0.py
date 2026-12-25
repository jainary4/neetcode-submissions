# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        '''the way we solve this is using the same idea as reversing a sub part of the linked list but here we need to make sure that every part we are taking has k elements and then we need to reverse and rewire the half before and the half after the reversing. '''
        if not head or k==1:
            return head
        dummy= ListNode(0,head)
        sub_head=dummy # this will be our place holder to get the element from where we start reversing
        while True:
            k_node= sub_head
            for _ in range(k):
                k_node=k_node.next
                if not k_node:
                    return dummy.next # if there are no k elements left that means we have done all the reversing of the previous groups as if the length of the list is k or more we have atleast one group if not we just return the head which is dummy.next as there is nothing to reverse
            
            # now we need to reverse the k elements we just traversed. k_node after the loop will be at the element the last to reverse. so we can mark start at sub_head.next as sub head starts from dummy
            start= sub_head.next
            prev= None
            curr= start 
            for _ in range(k):
                nxt= curr.next
                curr.next=prev
                prev=curr
                curr=nxt
            # now we need to rewire. curr is the element after the reversed part, prev is the first element now and so sub_head.next=prev and k_node.next
            sub_head.next=prev
            start.next= curr # this wires the last element after the reversing to the the next element after the reversed part 
            # we need to wire sub_head to the element before the next set of k elements which is the last element of reversed part which is start
            sub_head= start

