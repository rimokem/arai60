# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        sum_node = dummy
        node1 = l1
        node2 = l2
        carry = 0
        while node1 is not None or node2 is not None:
            value1 = node1.val if node1 is not None else 0
            value2 = node2.val if node2 is not None else 0

            carry, digit = divmod(value1 + value2 + carry, 10)
            sum_node.next = ListNode(digit)

            sum_node = sum_node.next
            node1 = node1.next if node1 is not None else None
            node2 = node2.next if node2 is not None else None

        if carry != 0:
            sum_node.next = ListNode(carry)

        return dummy.next
