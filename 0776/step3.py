from typing import Optional


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left, self.right = None, None


class Solution:
    def split_b_s_t(self, root: TreeNode, v: int) -> TreeNode:
        small_dummy = TreeNode(0)
        large_dummy = TreeNode(0)
        small_tail = small_dummy
        large_tail = large_dummy

        node = root
        while node is not None:
            if node.val <= v:
                small_tail.right = node
                small_tail = node
                node = node.right
                small_tail.right = None
            else:
                large_tail.left = node
                large_tail = node
                node = node.left
                large_tail.left = None

        small_root = small_dummy.right
        large_root = large_dummy.left

        def count(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0

            count = 0
            nodes_to_visit = [node]
            while nodes_to_visit:
                node = nodes_to_visit.pop()
                count += 1
                if node.left is not None:
                    nodes_to_visit.append(node.left)
                if node.right is not None:
                    nodes_to_visit.append(node.right)
            return count

        if count(small_root) > count((large_root)):
            return small_root
        else:
            return large_root
