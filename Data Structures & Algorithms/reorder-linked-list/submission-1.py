# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

  def reorderList(self, head: Optional[ListNode]) -> None:
    """Reorder a singly linked list in place by slicing, reversing the second half, and alternating merge."""
    if not head or not head.next:
      return

    curr = head
    count = 0
    while curr is not None:
      curr = curr.next
      count += 1

    mid = (count - 1) // 2
    # we need to slice the list at the middle element the linked list from head upto the middle element will be in the fist half and the other half will have the remaining elements
    first_head = head
    node = head

    while mid > 0:
      node = node.next
      mid = mid - 1

    second_head = node.next
    node.next = None
    # now first head has the head of the first linked list anf the second_head has the head of the second linked list
    # we need to reverse the second linked list now
    prev = None
    curr2 = second_head
    while curr2:
      nxt = curr2.next
      curr2.next = prev
      prev = curr2
      curr2 = nxt
    # now prev is the head of the second reversed linked list
    reversed_second_head = prev
    # we need to merge reversed_second_head and first_head linked list
    dummy = ListNode(0)
    tail = dummy
    while reversed_second_head and first_head:
      # we will add the element to the tail from the first list first and then from the second reversed list
      tail.next = first_head
      first_head = first_head.next
      tail = tail.next
      tail.next = reversed_second_head
      reversed_second_head = reversed_second_head.next
      tail = tail.next

    if reversed_second_head is not None and first_head is None:
      tail.next = reversed_second_head
    else:
      tail.next = first_head

        

        