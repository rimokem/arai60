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
                if fast is slow:
                    return fast
            return None

        meeting_node = get_meeting_node(head)
        if meeting_node is None:
            return None

        from_start = head
        from_meeting = meeting_node
        while from_start is not from_meeting:
            from_start = from_start.next
            from_meeting = from_meeting.next
        return from_start
