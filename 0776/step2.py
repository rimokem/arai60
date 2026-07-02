from typing import Optional


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left, self.right = None, None


class Solution:
    def split_b_s_t(self, root: TreeNode, v: int) -> TreeNode:
        smaller_dummy = TreeNode(0)
        larger_dummy = TreeNode(0)

        smaller_tail = smaller_dummy
        larger_tail = larger_dummy

        node = root
        while node is not None:
            if node.val <= v:
                smaller_tail.right = node
                smaller_tail = node
                node = node.right
                smaller_tail.right = None
            else:
                larger_tail.left = node
                larger_tail = node
                node = node.left
                larger_tail.left = None

        smaller_root = smaller_dummy.right
        larger_root = larger_dummy.left

        def count_nodes(node: Optional[TreeNode]) -> int:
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

        if count_nodes(smaller_root) > count_nodes(larger_root):
            return smaller_root
        else:
            return larger_root
