# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        node_and_visited = [(root, False)]
        previous_value = None

        while node_and_visited:
            node, visited = node_and_visited.pop()
            if visited:
                if previous_value is not None and node.val <= previous_value:
                    return False
                previous_value = node.val
                continue
            if node.right is not None:
                node_and_visited.append((node.right, False))
            node_and_visited.append((node, True))
            if node.left is not None:
                node_and_visited.append((node.left, False))

        return True
