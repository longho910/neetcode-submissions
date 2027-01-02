# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur = head
        count_node = 0
        while cur:
            count_node += 1
            cur = cur.next

        node_to_be_removed = count_node - n + 1

        # if count_node == 1:
        #     if n == 1:
        #         head = None
        #         return head

        count = 0
        cur = head
        prev = None
        while cur:
            count += 1
            if count == node_to_be_removed:
                if prev is None:
                    head = head.next
                    return head
                else:
                    prev.next = cur.next
                    cur.next = None
            else:
                prev = cur
                cur = cur.next

        return head
