# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def get_meeting_node(head: Optional[ListNode]) -> Optional[ListNode]:
            fast = head
            slow = head
            while (fast is not None) and (fast.next is not None):
                fast = fast.next.next
                slow = slow.next
                if fast == slow:
                    return slow
            return None

        meeting_node = get_meeting_node(head)
        if meeting_node is None:
            return None

        p1 = head
        p2 = meeting_node
        while p1 != p2:
            p1 = p1.next
            p2 = p2.next
        return p1
