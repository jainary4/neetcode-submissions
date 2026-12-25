# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        ''' the logic behind this problem is to slice , reverse and then alternate merge the linked list and then return dummy.next which will be the head of the head of the reordered linked list. we will slice it in the middle. '''
        curr=head
        count=0
        while curr is not None:
            curr=curr.next
            count+=1
        
        mid= count//2
        # we need to slice the list at the middle element the linked list from head upto the middle element will be in the fist half and the other half will have the remaining elements
        first_head=head
        node= head

        while mid>0:
            node= node.next
            mid=mid-1

        second_head= node.next
        node.next= None
        # now first head has the head of the first linked list anf the second_head has the head of the second linked list 
        # we need to reverse the second linked list now 
        prev=None
        curr2=second_head
        while curr2:
            nxt= curr2.next
            curr2.next=prev
            prev=curr2
            curr2=nxt
        # now prev is the head of the second reversed linked list
        reversed_second_head= prev
        # we need to merge reversed_second_head and first_head linked list
        dummy= ListNode(0)
        tail=dummy 
        while reversed_second_head and first_head:
            # we will add the element to the tail from the first list first and then from the second reversed list
            tail.next= first_head
            first_head=first_head.next
            tail=tail.next
            tail.next=reversed_second_head
            reversed_second_head=reversed_second_head.next
            tail=tail.next
        
        if reversed_second_head is not None and first_head is None:
            tail.next= reversed_second_head
        else:
            tail.next= first_head
        
        head= dummy.next
        

        

        