from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def mergeTrees(
        self, root1: Optional[TreeNode], root2: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        def merge_node(
            node1: Optional[TreeNode], node2: Optional[TreeNode]
        ) -> Optional[TreeNode]:
            if node1 is None and node2 is None:
                return None

            val = 0
            if node1 is not None:
                val += node1.val
            if node2 is not None:
                val += node2.val
            return TreeNode(val)

        root = merge_node(root1, root2)
        if root is None:
            return root

        stack = [(root, root1, root2)]
        while stack:
            node, node1, node2 = stack.pop()
            left1 = node1.left if node1 is not None else None
            left2 = node2.left if node2 is not None else None
            right1 = node1.right if node1 is not None else None
            right2 = node2.right if node2 is not None else None

            node.left = merge_node(left1, left2)
            node.right = merge_node(right1, right2)

            if node.left is not None:
                stack.append((node.left, left1, left2))
            if node.right is not None:
                stack.append((node.right, right1, right2))

        return root
