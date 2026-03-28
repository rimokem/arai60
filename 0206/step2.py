# Definition for singly-linked list.
from typing import Optional

from click import Tuple


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def _reverse_list(
            node: Optional[ListNode],
        ) -> Tuple[Optional[ListNode], Optional[ListNode]]:
            if node is None or node.next is None:
                return node, node

            node_next = node.next
            node.next = None
            reversed_head, reversed_tail = _reverse_list(node_next)

            reversed_tail.next = node
            reversed_tail = reversed_tail.next

            return reversed_head, reversed_tail

        reversed_head, reversed_tail = _reverse_list(head)
        return reversed_head
