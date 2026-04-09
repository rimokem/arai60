# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        node = head

        while node is not None:
            if node.next is None or node.val != node.next.val:
                tail.next = node
                tail = tail.next
                node = node.next
                tail.next = None
            else:
                duplicated_value = node.val
                while node is not None and node.val == duplicated_value:
                    node = node.next

        return dummy.next
