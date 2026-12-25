# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        '''we solve this using 2 pointers and comparing values we first use a dummy pointer = ListNode(0) and Tail= dummy we then comapre list1.val <= list2.val if its true then we make tail.next= list1 because we want to make the final merged linked list sorted as well and advance list1= list1.next and tail= tail.next else we will add list2 to tail.next and advance both and at the end we will return dummy.next because that keeps the head of the linked list that has been merged in place for me we do this till either list1 or list2 is None''' 
        dummy= ListNode(0)
        tail=dummy
        while list1 and list2 :
            if list1.val<= list2.val:
                # we will add list1 to the next of tail 
                tail.next= list1
                list1=list1.next 
                tail= tail.next
            else:
                tail.next=list2
                list2=list2.next
                tail=tail.next
        # instead of running 2 while loops to enter the remaning elements of either of the loops that hasn't reached the end yet we can just wire it to the tail linked list we are building since its a linked list 
        if list1 is not None and list2 is None:
            tail.next=list1 
        else:
            tail.next=list2

        return dummy.next
        