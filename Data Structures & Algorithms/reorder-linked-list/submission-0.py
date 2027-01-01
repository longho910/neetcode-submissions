# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find the middle of the list (list 1 might be longer)
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # slow is now the middle (last in the first list)
        # reverse the second list
        second = slow.next
        slow.next = None

        prev = None
        while second:
            nxt = second.next # save the rest of the list
            second.next = prev
            prev = second
            second = nxt
        
        # after the reverse, last node of second list will be prev
        # now merge the 2
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2


