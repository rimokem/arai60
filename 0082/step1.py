# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_head = ListNode(-1, head)
        node = new_head

        while node.next is not None and node.next.next is not None:
            if node.next.val != node.next.next.val:
                node = node.next
                continue

            while node.next.next is not None and node.next.val == node.next.next.val:
                node.next = node.next.next
            node.next = node.next.next

        return new_head.next
