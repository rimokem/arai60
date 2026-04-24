from typing import Optional, List


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        node_groups = []

        def helper(node: Optional[TreeNode], level: int) -> None:
            if node is None:
                return

            if len(node_groups) == level:
                node_groups.append([])

            node_groups[level].append(node.val)

            helper(node.left, level + 1)
            helper(node.right, level + 1)

        helper(root, 0)
        return node_groups
